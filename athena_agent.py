# athena_agent.py

import os
import json
from dotenv import load_dotenv
import streamlit as st  # Import Streamlit for caching

# Import Google's classes
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.output_parsers import JsonOutputParser, StrOutputParser
from langchain_community.document_loaders import DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

from prompts import (
    CLASSIFIER_PROMPT,
    EXTRACTOR_PROMPT,
    RESPONSE_PROMPT,
    TICKET_SUMMARY_PROMPT
)

# Load environment variables
load_dotenv()
if os.getenv("GOOGLE_API_KEY") is None:
    raise ValueError("GOOGLE_API_KEY not found in .env file")


# --- Knowledge Base Setup ---
# Use Streamlit's resource caching for this function
@st.cache_resource
def get_retriever():
    """Creates and returns a vector store retriever from documents in the kb_docs directory."""
    loader = DirectoryLoader('./kb_docs/', glob="**/*.txt", show_progress=True)
    documents = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    texts = text_splitter.split_documents(documents)

    embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")

    vectorstore = FAISS.from_documents(texts, embeddings)
    return vectorstore.as_retriever(search_kwargs={"k": 2})


# --- Main Analysis Function ---
# Use Streamlit's data caching for the main analysis function
@st.cache_data
def analyze_interaction(conversation_text: str) -> dict:
    """
    Analyzes a customer conversation using a multi-step AI process.
    The _retriever argument is unused but necessary for Streamlit's caching to work correctly
    when the retriever is passed from the main script.
    """
    retriever = get_retriever()
    llm = ChatGoogleGenerativeAI(temperature=0, model="gemini-1.5-flash", convert_system_message_to_human=True)

    # The rest of the logic remains the same
    classifier_chain = CLASSIFIER_PROMPT | llm | JsonOutputParser()
    extractor_chain = EXTRACTOR_PROMPT | llm | JsonOutputParser()

    classification_result = classifier_chain.invoke({"conversation_text": conversation_text})
    key_info = extractor_chain.invoke({"conversation_text": conversation_text})

    intent = classification_result.get("intent", "N/A")
    sentiment = classification_result.get("sentiment", "N/A")
    issue_summary = key_info.get("issue_summary", "")

    retrieved_docs = retriever.invoke(issue_summary)
    kb_context = "\n\n".join([doc.page_content for doc in retrieved_docs])

    response_chain = RESPONSE_PROMPT | llm | StrOutputParser()
    draft_response = response_chain.invoke({
        "intent": intent,
        "sentiment": sentiment,
        "conversation_text": conversation_text,
        "kb_context": kb_context
    })

    ticket_summary_chain = TICKET_SUMMARY_PROMPT | llm | StrOutputParser()
    ticket_summary = ticket_summary_chain.invoke({
        "intent": intent,
        "sentiment": sentiment,
        "key_info": json.dumps(key_info),
        "conversation_text": conversation_text
    })

    final_analysis = {
        "classification": classification_result,
        "extracted_info": key_info,
        "retrieved_docs": [doc.metadata for doc in retrieved_docs],
        "draft_response": draft_response,
        "ticket_summary": ticket_summary
    }

    return final_analysis