# Athena - AI Customer Success Co-Pilot

Athena is an advanced AI agent designed to empower customer support teams by automating the analysis of interaction logs. It acts as an intelligent co-pilot for human agents, providing them with a complete briefing package that includes **sentiment analysis**, **key issue identification**, a **fact-checked response draft**, and an **internal ticket summary**.

The core mission of this project is to leverage **Generative AI** to enhance agent efficiency, improve response quality, and ultimately create a better customer experience.

---

## ✨ Core Features

- **Agentic AI Workflow**  
  Operates as an autonomous agent that perceives its environment (conversation logs), reasons about customer intent, uses tools to gather information, and takes multiple actions to achieve its goal.

- **Retrieval-Augmented Generation (RAG)**  
  Ensures factual accuracy by querying a local knowledge base built with a **FAISS** vector database. This grounds the LLM's outputs in reliable internal documentation, preventing hallucinations.

- **Dual Output Generation**
  - **Customer-Facing Response**: Professional and empathetic, ready for review and sending.  
  - **Internal Ticket Summary**: Structured output for systems like Jira or Zendesk, automating documentation.

- **Human-in-the-Loop Feedback (RLHF)**  
  UI includes a feedback mechanism for agents to rate AI suggestions, enabling continuous improvement through fine-tuning.

- **Optimized & Efficient**  
  Caching for both the knowledge base retriever and analysis function, ensuring faster responses and reduced API costs.

---

## 🛠️ Tech Stack

**Backend:** Python  

**AI & Machine Learning:**  
- LLM Orchestration: [LangChain](https://www.langchain.com/)  
- Generative Models: Google Gemini API (`gemini-1.5-flash`)  
- Embeddings & Vector Store: GoogleGenerativeAIEmbeddings, FAISS  

**Web Framework & UI:** [Streamlit](https://streamlit.io/)  

**Environment Management:** `python-dotenv`  

---

## ⚙️ System Architecture

1. **Perceive & Analyze**  
   - Ingest raw conversation text.  
   - Classify customer intent and sentiment.  

2. **Reason & Plan**  
   - Identify the core issue from the initial analysis.  

3. **Use Tools (RAG)**  
   - Query FAISS vector store with the core issue to retrieve relevant articles.  

4. **Synthesize & Act**  
   - Combine analysis with retrieved context.  
   - Generate two outputs: customer-facing response and internal ticket summary.  

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.9+
- Google AI API Key

### 2. Installation

```bash
# Clone the repository
git clone https://github.com/your-username/athena-project.git
cd athena-project

# Create and activate a virtual environment
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Environment Setup
Create a .env file in the root directory and add your Google AI API key:
```dotenv
GOOGLE_API_KEY="your-google-api-key-here"
```

### 4. Run the Application
```bash
python -m streamlit run main.py
```
The application will open automatically in your default browser.

## 🔮 Future Enhancements
- **Function Calling**  
    Enable the agent to take direct actions (e.g., create a Jira ticket, fetch live customer data).
- **Conversational Memory**   
    Convert the UI into a real-time chat interface with persistent context.
- **Dynamic Reasoning (ReAct)**   
    Implement ReAct for adaptive decision-making, allowing the agent to determine whether to search, ask clarifying questions, or act immediately.