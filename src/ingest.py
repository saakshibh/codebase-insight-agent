import os
from dotenv import load_dotenv
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, StorageContext, Settings
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
import chromadb

load_dotenv()

# Setup Gemini Embeddings
# Update the model_name to the currently supported version
Settings.embed_model = GoogleGenAIEmbedding(model_name="gemini-embedding-2")

def run_ingestion():
    db = chromadb.PersistentClient(path="./chroma_db")
    chroma_collection = db.get_or_create_collection("codebase_collection")
    vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
    storage_context = StorageContext.from_defaults(vector_store=vector_store)

    documents = SimpleDirectoryReader("./data").load_data()
    # Note: If your existing chroma_db contains vectors from the old model, 
    # you may need to clear the directory to avoid dimension mismatch errors.
    VectorStoreIndex.from_documents(documents, storage_context=storage_context)
    print("Ingestion complete using Gemini!")

if __name__ == "__main__":
    run_ingestion()