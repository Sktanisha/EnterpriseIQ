
from app.rag.vector_store import vector_store


def run_retrieval_test(question: str):
    print("\n" + "=" * 60)
    print(f"QUESTION: {question}")
    print("=" * 60)

    results = vector_store.search(
        query=question,
        top_k=3
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    if not documents:
        print("No documents retrieved.")
        return

    for index, (text, metadata, distance) in enumerate(
        zip(documents, metadatas, distances),
        start=1
    ):
        print(f"\nResult {index}")
        print(f"Filename: {metadata.get('filename')}")
        print(f"Chunk index: {metadata.get('chunk_index')}")
        print(f"Distance: {distance:.4f}")
        print(f"Text: {text}")


if __name__ == "__main__":

    print("BGE RETRIEVAL TEST")
    print("Collection migration verification")

    print(f"\nStored BGE chunks: {vector_store_count if False else 'Checking through search'}")

    test_questions = [
        "How many annual paid leave days do employees receive?",
        "How many days of paid sick leave are provided?",
        "How many days per week can employees work remotely?",
        "What is the company's office parking policy?"
    ]

    for question in test_questions:
        run_retrieval_test(question)
