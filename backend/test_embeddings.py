
from app.rag.embeddings import embedding_service

texts = [
    "Employees receive 20 days of annual paid leave.",
    "Employees receive 10 days of paid sick leave."
]

embeddings = embedding_service.generate_embeddings(
    texts,
    input_type="passage"
)

print("Number of embeddings:", len(embeddings))
print("Embedding dimensions:", len(embeddings[0]))
print("First 5 values:", embeddings[0][:5])
