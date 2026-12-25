from app.rag.embeddings import embedding_service

result = embedding_service.generate_embeddings(
    ["Employees receive 20 days of annual paid leave."],
    input_type="query"
)

print("Embedding test successful!")
print("Dimensions:", len(result[0]))