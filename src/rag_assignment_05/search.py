import json
from pathlib import Path

import numpy as np

from rag_assignment_05.embedder import generate_query_embedding


def cosine_similarity(vector_a: list, vector_b: list) -> float:             # Calculates similarity between two vectors
    """Calculate cosine similarity between two vectors."""

    a = np.array(vector_a)
    b = np.array(vector_b)

    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        return 0.0

    return float(np.dot(a, b) / denominator)


def search_chunks(                                  # Compares the question against saved document vectors.
    question: str,
    vector_file: Path,
    top_k: int = 5
) -> list:
    """Find the most relevant document chunks for a question."""

    with open(vector_file, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    question_vector = generate_query_embedding(question)            # Converts the user's question into a vector

    for chunk in chunks:
        chunk["similarity"] = cosine_similarity(
            question_vector,
            chunk["embedding"]
        )

    ranked_chunks = sorted(                         # Ranks chunks from highest to lowest similarity
        chunks,
        key=lambda chunk: chunk["similarity"],
        reverse=True
    )

    return ranked_chunks[:top_k]                    # Returns the five highest-ranked chunks.
