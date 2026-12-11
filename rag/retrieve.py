

def retrieve_context(query: str, documents: list, top_k: int = 3):
    results = []

    print(f"Loaded {len(documents)} documents")

    query_words = query.lower().split()

    for doc in documents:
        score = 0

        content = doc["content"].lower()

        for word in query_words:
            if word in content:
                score += 1

        if score > 0:
            results.append(
                {
                    "file": doc["file"],
                    "content": doc["content"],
                    "score": score
                }
            )

    results.sort(key=lambda x: x["score"], reverse=True)

    return results
