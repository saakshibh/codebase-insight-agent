import os
from dotenv import load_dotenv
import chromadb
from llama_index.core import VectorStoreIndex, Settings
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.llms.google_genai import GoogleGenAI
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding

load_dotenv()

# 1. SETUP GLOBAL SETTINGS
Settings.embed_model = GoogleGenAIEmbedding(model_name="gemini-embedding-2-preview")
Settings.llm = GoogleGenAI(model="gemini-3.5-flash") 

# 2. Setup ChromaDB connection
db = chromadb.PersistentClient(path="./chroma_db")
chroma_collection = db.get_or_create_collection("codebase_collection")
vector_store = ChromaVectorStore(chroma_collection=chroma_collection)

# 3. Load the index
index = VectorStoreIndex.from_vector_store(vector_store=vector_store)

# Configure the query engine to be citation-aware
# similarity_top_k=3 ensures we look at the 3 most relevant chunks of code
query_engine = index.as_query_engine(similarity_top_k=3)

def get_answer(question):
    # Perform the query
    response = query_engine.query(question)
    
    # Extract sources from response metadata
    answer = str(response)
    sources = []
    
    for node in response.source_nodes:
        # LlamaIndex stores the file path in metadata during ingestion
        # We use .get() to avoid errors if the key is missing
        file_name = node.metadata.get("file_name", "Unknown File")
        sources.append(file_name)
    
    # Remove duplicates and format sources
    unique_sources = list(set(sources))
    
    if unique_sources:
        citation_text = "\n\n**Sources:** " + ", ".join(unique_sources)
        return answer + citation_text
    
    return answer