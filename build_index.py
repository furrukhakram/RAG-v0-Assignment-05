from pathlib import Path

from rag_assignment_05.vector_store import build_vector_store

# Your Documents/ and data/ folders are excluded from Git, which is correct for privacy. However, a fresh GitHub clone won't contain data/vectors.json
def main():
    documents_folder = Path("Documents")
    output_file = Path("data/vectors.json")             

    if not documents_folder.exists():
        raise FileNotFoundError(
            "Documents folder not found. "
            "Please add your PDF documents first."
        )

    build_vector_store(
        documents_folder=documents_folder,
        output_file=output_file
    )


if __name__ == "__main__":
    main()
