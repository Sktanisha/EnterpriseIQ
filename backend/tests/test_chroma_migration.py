
from app.rag.vector_store import (
    legacy_collection,
    collection
)

print("\n===== CHROMADB MIGRATION INSPECTION =====")

print(
    "Original NVIDIA collection:",
    legacy_collection.name
)

print(
    "Original chunk count:",
    legacy_collection.count()
)

print(
    "New BGE collection:",
    collection.name
)

print(
    "New BGE chunk count:",
    collection.count()
)

# Inspect existing records without retrieving embeddings
if legacy_collection.count() > 0:

    records = legacy_collection.get(
        limit=5,
        include=["documents", "metadatas"]
    )

    print("\n===== SAMPLE ORIGINAL RECORDS =====")

    for index, (text, metadata) in enumerate(
        zip(records["documents"], records["metadatas"]),
        start=1
    ):
        print(f"\nRecord {index}")
        print("Filename:", metadata.get("filename"))
        print("Document ID:", metadata.get("document_id"))
        print("Chunk index:", metadata.get("chunk_index"))
        print("Text:", text[:150])


print("\n===== INSPECTION COMPLETE =====")
