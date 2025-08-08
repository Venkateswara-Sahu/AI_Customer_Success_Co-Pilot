# main.py

import streamlit as st
from athena_agent import analyze_interaction, get_retriever
from feedback_handler import save_feedback

# --- Streamlit Page Configuration ---
st.set_page_config(
    page_title="Athena - AI Co-Pilot",
    page_icon="🤖",
    layout="wide"
)

# --- Initialize Session State ---
# This is crucial for managing UI state, like showing the feedback form.
if 'feedback_submitted' not in st.session_state:
    st.session_state.feedback_submitted = False
if 'show_feedback_form' not in st.session_state:
    st.session_state.show_feedback_form = False
if 'analysis_result' not in st.session_state:
    st.session_state.analysis_result = None

# --- UI Title ---
st.title("🤖 Athena - AI Customer Success Co-Pilot")
st.markdown(
    """This tool uses an **AI Agent** with a **Knowledge Base (RAG)** to provide accurate solutions 
    and generates **Internal Ticket Summaries**. Your feedback helps improve the AI!"""
)

# --- Sample Conversation ---
sample_convo = """Customer: Hi, my name is Jane Doe and I'm having a really frustrating time with my Nextiva Business Phone. The call forwarding feature isn't working. I've tried setting it up to forward to my mobile, but it just goes to voicemail. I've followed the guide online and it's still not working. This is critical for my business! My account number is CUST12345.

Agent: I understand how frustrating that must be, Jane. I can see how important it is to get this working. Let me see how I can help you with that.
"""

# --- UI Layout ---
st.subheader("Enter Customer Conversation Log")
conversation_text = st.text_area("Paste the full conversation text here:", value=sample_convo, height=200,
                                 key="convo_input")

if st.button("✨ Analyze Interaction", use_container_width=True, type="primary"):
    if not conversation_text.strip():
        st.error("Please paste a conversation to analyze.")
    else:
        # Reset feedback state on new analysis
        st.session_state.feedback_submitted = False
        st.session_state.show_feedback_form = False
        with st.spinner("Athena is thinking... This may take a moment. 🧠"):
            try:
                # The retriever is loaded once and cached
                retriever = get_retriever()
                # The analysis is cached based on the input text
                st.session_state.analysis_result = analyze_interaction(conversation_text)
            except Exception as e:
                st.error(f"An error occurred: {e}")
                st.info("Please check your API key and project setup.")

# --- Display Results if available ---
if st.session_state.analysis_result:
    result = st.session_state.analysis_result
    st.divider()
    st.subheader("✅ Analysis Complete")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Customer-Facing Draft")
        st.markdown(result["draft_response"])

        with st.expander("See Retrieved Knowledge Base Articles"):
            if result["retrieved_docs"]:
                for doc in result["retrieved_docs"]:
                    st.success(f"Source: {doc.get('source', 'N/A')}")
            else:
                st.info("No specific articles were retrieved for this query.")

    with col2:
        st.markdown("#### Internal Ticket Summary")
        st.text_area(
            label="Generated for internal systems like Jira/Zendesk:",
            value=result["ticket_summary"],
            height=300
        )

    st.divider()

    # --- Feedback Section ---
    if st.session_state.feedback_submitted:
        st.success("Thank you for your feedback!")
    else:
        st.markdown("#### Was this analysis helpful?")
        feedback_col1, feedback_col2 = st.columns(2)

        with feedback_col1:
            if st.button("👍 Good Response", use_container_width=True):
                save_feedback(conversation_text, result["draft_response"], "Good")
                st.session_state.feedback_submitted = True
                st.rerun()

        with feedback_col2:
            if st.button("👎 Bad Response", use_container_width=True):
                st.session_state.show_feedback_form = True

        if st.session_state.show_feedback_form:
            with st.form("feedback_form"):
                feedback_comments = st.text_area("How could this be improved?")
                submitted = st.form_submit_button("Submit Feedback")
                if submitted:
                    save_feedback(conversation_text, result["draft_response"], "Bad", feedback_comments)
                    st.session_state.feedback_submitted = True
                    st.session_state.show_feedback_form = False
                    st.rerun()