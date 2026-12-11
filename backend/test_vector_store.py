
from app.rag.vector_store import vector_store

sample_chunks = [
    {
        "chunk_index": 0,
        "text": "Employees receive 20 days of annual paid leave.",
        "start_char": 0,
        "end_char": 48
    },
    {
        "chunk_index": 1,
        "text": "Employees receive 10 days of paid sick leave.",
        "start_char": 49,
        "end_char": 96
    },
    {
        "chunk_index": 2,
        "text": "Employees may work remotely up to two days per week.",
        "start_char": 97,
        "end_char": 151
    }
]

# Store the document chunks
result = vector_store.add_documents(
    chunks=sample_chunks,
    filename="sample_hr_policy.pdf"
)

print("Storage result:", result)

# Search the vector database
search_results = vector_store.search(
    "How many vacation days do employees receive?",
    top_k=2
)

print("\nSearch results:")
for text in search_results["documents"][0]:
    print("-", text)
