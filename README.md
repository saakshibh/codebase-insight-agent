Codebase Insight Agent
A smart RAG-based AI assistant designed to index your code repositories and provide accurate, context-aware answers about your codebase. Built with Python, LlamaIndex, Google Gemini, and Streamlit.

🚀 Features
Code Understanding: Uses Gemini 3.5 Flash for high-speed analysis of complex code structures.

Smart Retrieval: Employs ChromaDB for efficient vector storage and semantic search.

Citations: Automatically cites specific files from your repository to support its answers.

Deployment Ready: Fully configured for deployment on Streamlit Community Cloud -- https://codebase-insight-agent-gryzdyslvpyjpzwas5a88p.streamlit.app/

🛠️ Tech Stack
Language: Python

LLM & Embeddings: Google Gemini (gemini-3.5-flash, gemini-embedding-2-preview)

Framework: LlamaIndex, Streamlit

Database: ChromaDB

Version Control: Git/GitHub

📋 Setup Instructions
Prerequisites
Python 3.10+

A Google AI Studio API Key (Get it here)

Installation
Clone the repository:

Bash
git clone https://github.com/saakshibh/codebase-insight-agent.git
cd codebase-insight-agent
Set up virtual environment:

Bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
Install dependencies:

Bash
pip install -r requirements.txt
Configure environment:
Create a .env file in the root directory and add your API key:

Plaintext
GOOGLE_API_KEY=your_actual_api_key_here
🏃 Running Locally
Run the Streamlit application:

Bash
streamlit run src/app.py
☁️ Deployment
This project is configured for deployment via Streamlit Community Cloud.

Ensure your requirements.txt is updated.

Connect your GitHub repository to Streamlit.

Add your GOOGLE_API_KEY in the Advanced Settings > Secrets section of your Streamlit app dashboard.
