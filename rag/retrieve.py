from vector_store.chroma_store import collection, model

def retrieve_context(query, top_k=3, max_distance=0.7):
    query_embedding = model.encode([query]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )

    docs = results["documents"][0]
    distances = results["distances"][0]

    filtered = [
        doc for doc, dist in zip(docs, distances)
        if dist < max_distance
    ]

    return filtered
