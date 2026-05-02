from langchain_community.embeddings import OllamaEmbeddings

# 1. Initialize the local embedding model
print("Waking up the embedding model...")
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# 2. Test it by turning a simple sentence into a mathematical vector
text_to_embed = "This is a test document for our local RAG assistant."
print(f"Embedding text: '{text_to_embed}'")

vector = embeddings.embed_query(text_to_embed)

# 3. Print the result
print("\n--- Success! ---")
print(f"Generated a vector with {len(vector)} dimensions.")
print(f"First 5 numbers in the vector: {vector[:5]}")