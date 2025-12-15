from etl.extract_pdf import extract_pdf_text
from vector_store.chroma_store import add_documents
from rag.retrieve import retrieve_context

# Correct absolute path
pdf_path = "data/pdfs/ai_notes.pdf"

raw_text = extract_pdf_text(pdf_path)

# Simple chunking
chunks = [p.strip() for p in raw_text.split("\n") if len(p.strip()) > 50]

add_documents(chunks)

queries = [
    "What is ETL?",
    "Explain vector databases",
    "How to cook biriyani"
]

for q in queries:
    print(f"\nQuery: {q}")
    context = retrieve_context(q)

    if context:
        print("Retrieved Context:")
        for c in context:
            print("-", c)
    else:
        print("❌ No relevant context found")
