
from sentence_transformers import SentenceTransformer

print("Loading BGE-small model...")

model = SentenceTransformer("BAAI/bge-small-en-v1.5")

texts = [
    "Employees receive 20 days of annual paid leave.",
    "Employees receive 10 days of paid sick leave."
]

embeddings = model.encode(
    texts,
    normalize_embeddings=True
)

print("\nEmbedding test successful!")
print("Number of texts:", len(embeddings))
print("Embedding dimensions:", len(embeddings[0]))
print("Model:", model.get_sentence_embedding_dimension())
print("First embedding sample:", embeddings[0][:5])
