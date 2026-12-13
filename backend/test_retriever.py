
from app.rag.retriever import retriever


question = "How many annual leave days do employees receive?"

results = retriever.retrieve(
    question=question,
    top_k=3
)

print("\nQuestion:", question)
print("\nRetrieved documents:")

for result in results:
    print("\nSource:", result["source"])
    print("Chunk:", result["chunk_index"])
    print("Content:", result["text"])
    print("Distance:", result["relevance_distance"])
