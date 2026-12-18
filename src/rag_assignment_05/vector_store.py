import json
from pathlib import Path

from rag_assignment_05.indexer import build_chunks
from rag_assignment_05.embedder import generate_embeddings


def build_vector_store(
    documents_folder: Path,
    output_file: Path,
    batch_size: int = 20
) -> list:
    """Generate embeddings and save chunks with their vectors."""

    chunks = build_chunks(documents_folder)

    for start in range(0, len(chunks), batch_size):
        batch = chunks[start:start + batch_size]

        texts = [chunk["text"] for chunk in batch]

        vectors = generate_embeddings(texts)

        for chunk, vector in zip(batch, vectors):
            chunk["embedding"] = vector

        print(
            f"Processed {min(start + batch_size, len(chunks))}"
            f" of {len(chunks)} chunks"
        )

    output_file.parent.mkdir(parents=True, exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False)

    print(f"\nVector store saved to: {output_file}")

    return chunks
