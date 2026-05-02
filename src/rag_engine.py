import os
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.prompts import PromptTemplate

# Point to the database we just built
CHROMA_PATH = "db"

# The instructions for the AI
PROMPT_TEMPLATE = """
You are a helpful and precise assistant. Answer the question based ONLY on the following context. 
If the answer is not contained within the context, say "I cannot answer this based on the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""

def ask_assistant(query_text: str):
    """Searches the database and generates an answer using local LLM."""
    
    # 1. Initialize the exact same embedding model used for ingestion
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    # 2. Connect to the local Chroma database
    db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)

    # 3. Search the DB for the most relevant chunks
    results = db.similarity_search(query_text, k=3)

    if not results:
        return "Unable to find any relevant information in the documents.", []

    # 4. Combine the retrieved chunks into a single block of text (the context)
    context_text = "\n\n---\n\n".join([doc.page_content for doc in results])

    # 5. Build the final prompt using our template
    prompt_template = PromptTemplate.from_template(PROMPT_TEMPLATE)
    prompt = prompt_template.format(context=context_text, question=query_text)

    # 6. Initialize Llama 3 via Ollama
    # temperature=0 ensures the model is highly factual and doesn't hallucinate
    model = ChatOllama(model="llama3", temperature=0)
    
    # 7. Generate the response
    response = model.invoke(prompt)
    
    # Extract the source file names so we know where the info came from
    sources = [doc.metadata.get("source", "Unknown") for doc in results]
    
    return response.content, list(set(sources))

# A quick way to test the engine directly from the terminal
if __name__ == "__main__":
    print("Booting up the RAG Engine...")
    test_query = "What is the main topic of this document?" 
    
    print(f"Query: '{test_query}'\n")
    print("Searching database and thinking...\n")
    
    answer, sources = ask_assistant(test_query)
    
    print("--- Answer ---")
    print(answer)
    print("\n--- Sources Used ---")
    print(sources)