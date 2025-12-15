import chromadb
from chromadb.utils import embedding_functions

def create_collection():
    client = chromadb.Client()

    embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="all-MiniLM-L6-v2"
    )

    collection = client.get_or_create_collection(
        name="pdf_rag",
        embedding_function=embedding_function
    )

    return collection
