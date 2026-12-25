
from app.rag.local_embeddings import local_embedding_service

texts = [
    "Employees receive 20 days of annual paid leave.",
    "Employees receive 10 days of paid sick leave."
]

embeddings = local_embedding_service.generate_embeddings(
    texts,
    input_type="passage"
)

print("Local embedding service test successful!")
print("Number of embeddings:", len(embeddings))
print("Dimensions:", len(embeddings[0]))

# Test query embeddings
query_embedding = local_embedding_service.generate_embeddings(
    ["How many annual leave days do employees receive?"],
    input_type="query"
)

print("Query embedding dimensions:", len(query_embedding[0]))

# Test empty input
empty_result = local_embedding_service.generate_embeddings([])

print("Empty input test:", empty_result)
