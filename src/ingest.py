import os
from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

# Define relative paths based on our root project folder
DATA_PATH = "data"
CHROMA_PATH = "db"

def main():
    # 1. LOAD: Read all PDFs from the data folder
    print(f"Loading PDFs from {DATA_PATH} directory...")
    loader = PyPDFDirectoryLoader(DATA_PATH)
    documents = loader.load()

    if not documents:
        print("No PDFs found in the 'data' folder. Please add a PDF and try again.")
        return

    print(f"Successfully loaded {len(documents)} pages.")

    # 2. SPLIT: Break the text into smaller chunks
    # LLMs have context limits, and vector searches work best on smaller paragraphs.
    print("Splitting text into manageable chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,   # Roughly 200-250 words per chunk
        chunk_overlap=200, # Overlap prevents cutting sentences/context in half
        length_function=len
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Split documents into {len(chunks)} chunks.")

    # 3. EMBED & STORE: Convert text to vectors and save to ChromaDB
    print("Initializing Ollama embedding model (nomic-embed-text)...")
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    print(f"Saving embeddings to local Chroma database at {CHROMA_PATH}...")
    db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PATH
    )
    
    print("\n--- Ingestion Complete! ---")
    print("Your documents are now vectorized and ready to be queried.")

if __name__ == "__main__":
    main()