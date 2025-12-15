import chromadb
from sentence_transformers import SentenceTransformer

# Load model manually (SAFE)
model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.Client()

collection = client.get_or_create_collection(
    name="pdf_docs"
)

def add_documents(chunks):
    embeddings = model.encode(chunks).tolist()
    ids = [str(i) for i in range(len(chunks))]

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=ids
    )
