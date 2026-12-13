
from app.rag.generator import rag_generator


question = "How many annual paid leave days do employees receive?"

result = rag_generator.generate_answer(question)

print("\nUSER QUESTION:")
print(question)

print("\nENTERPRISEIQ ANSWER:")
print(result["answer"])

print("\nDOCUMENT SOURCES:")

for source in result["sources"]:
    print(
        f"- {source['filename']} "
        f"(Chunk {source['chunk_index']})"
    )
