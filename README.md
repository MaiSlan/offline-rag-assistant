# Offline RAG Assistant

A fully offline, privacy-first Retrieval-Augmented Generation (RAG) application. This tool allows users to upload PDF documents and ask questions about them using local AI. No data is ever sent to the cloud, ensuring 100% privacy for sensitive documents.

## Features
* **100% Local Processing:** Uses Ollama to run large language models locally.
* **Built-in Document Ingestion:** Upload multiple PDFs directly through the web UI.
* **Local Vector Database:** Uses ChromaDB to store document embeddings on your hard drive.
* **Conversational Interface:** A clean, chat-like UI built with Streamlit.
* **Source Tracking:** The AI cites the specific document it used to generate its answer.

## 🛠️ Tech Stack
* **Frontend:** Streamlit
* **Orchestration:** LangChain
* **LLM & Embeddings:** Ollama (Llama 3 & Nomic-Embed-Text)
* **Vector Store:** ChromaDB
* **Language:** Python

## Prerequisites
1. Install [Python 3.9+](https://www.python.org/downloads/)
2. Install [Ollama](https://ollama.com/)
3. Pull the required local models via your terminal:
   ```bash
   ollama pull llama3
   ollama pull nomic-embed-text

## Installation & Setup
1. Clone this repository:

    ```bash
    git clone [https://github.com/YOUR-USERNAME/offline-rag-assistant.git](https://github.com/YOUR-USERNAME/offline-rag-assistant.git)
    cd offline-rag-assistant

2. Create and activate a virtual environment:

    ```bash
    python -m venv venv
    # On Windows:
    .\venv\Scripts\activate
    # On Mac/Linux:
    source venv/bin/activate

3. Install the dependencies:

    ```bash
    pip install -r requirements.txt


## How to Run
Double-click the run_app.bat file (on Windows) or run the following command in your terminal:

    ```bash
    streamlit run src/app.py
Navigate to the Admin / Upload tab in the sidebar to add your PDFs, then switch to the Chat tab to start asking questions!

*(Make sure to replace `YOUR-USERNAME` in the installation step once you have your GitHub link!)*