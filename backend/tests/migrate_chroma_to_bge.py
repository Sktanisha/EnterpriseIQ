
from app.rag.vector_store import (
    legacy_collection,
    collection
)

from app.rag.local_embeddings import local_embedding_service


BATCH_SIZE = 32


def migrate_documents():

    print("\n===== STARTING CHROMADB MIGRATION =====")

    # Step 1: Read all original records
    original_records = legacy_collection.get(
        include=["documents", "metadatas"]
    )

    original_ids = original_records["ids"]
    original_documents = original_records["documents"]
    original_metadatas = original_records["metadatas"]

    total_records = len(original_ids)

    print("Original records found:", total_records)
    print("Existing BGE records:", collection.count())

    if total_records == 0:
        print("No original records found. Migration stopped.")
        return

    # Step 2: Identify records already migrated
    existing_records = collection.get(
        include=["metadatas"]
    )

    existing_ids = set(existing_records["ids"])

    migrated_count = 0
    skipped_count = 0

    # Step 3: Process records in batches
    for start in range(0, total_records, BATCH_SIZE):

        end = min(start + BATCH_SIZE, total_records)

        batch_ids = original_ids[start:end]
        batch_documents = original_documents[start:end]
        batch_metadatas = original_metadatas[start:end]

        new_records = [
            (record_id, document, metadata)
            for record_id, document, metadata in zip(
                batch_ids,
                batch_documents,
                batch_metadatas
            )
            if record_id not in existing_ids
        ]

        if not new_records:
            skipped_count += len(batch_ids)
            continue

        ids, documents, metadatas = zip(*new_records)

        # Step 4: Generate fresh BGE embeddings
        embeddings = local_embedding_service.generate_embeddings(
            list(documents),
            input_type="passage"
        )

        # Step 5: Store in the new BGE collection
        collection.add(
            ids=list(ids),
            documents=list(documents),
            embeddings=embeddings,
            metadatas=list(metadatas)
        )

        migrated_count += len(ids)

        print(
            f"Migrated {migrated_count} / {total_records} records"
        )

    # Step 6: Verify migration
    final_count = collection.count()

    print("\n===== MIGRATION SUMMARY =====")
    print("Original NVIDIA records:", total_records)
    print("New records migrated:", migrated_count)
    print("Existing records skipped:", skipped_count)
    print("Final BGE collection count:", final_count)

    # Step 7: Validate the result
    if final_count < total_records:
        raise RuntimeError(
            "Migration incomplete. Please inspect the collections."
        )

    print("\nMigration completed successfully!")


if __name__ == "__main__":
    migrate_documents()
