
from yaml_parser import parse_yaml
import os
from dotenv import load_dotenv
load_dotenv()
import chromadb
from chromadb.utils import embedding_functions

import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


API_KEY = os.getenv("GOOGLE_API_KEY")

DATA_DIR = "data/k8s"


client = chromadb.PersistentClient(path="./db")


collection = client.get_or_create_collection(name="k8s_errors")



def google_embed(texts: list[str]) -> list[list[float]]:
    response = genai.embed_content(
        model="models/text-embedding-004",
        content=texts
    )
    # Extract the embedding from response
    embedding = response["embedding"]
    
    # Handle different response structures
    # If embedding is already a list of lists, return as is
    if isinstance(embedding, list) and len(embedding) > 0:
        if isinstance(embedding[0], list):
            # Already nested - return as is
            return embedding
        else:
            # Flat list of floats - wrap it in a list
            return [embedding]
    
    raise ValueError(f"Unexpected embedding type: {type(embedding)}")



def ingest_data(file_path: str):
    data = parse_yaml(file_path)
    embeddings_result = google_embed([data])
    # Extract the first embedding vector (should be a list of floats)
    embedding = embeddings_result[0]
    # Ensure embedding is a flat list of floats, not nested
    while isinstance(embedding, list) and len(embedding) > 0 and isinstance(embedding[0], list):
        embedding = embedding[0]
    collection.add(
        documents=[data],
        embeddings=[embedding],  # ChromaDB expects list of embedding vectors
        ids=[file_path],
    )

def ingest_all_data():
    for file in os.listdir(DATA_DIR):
        ingest_data(f"{DATA_DIR}/{file}")


if __name__ == "__main__":
    ingest_all_data()