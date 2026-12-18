from pathlib import Path
from rag_assignment_05.loader import load_all_pdfs
from rag_assignment_05.chunker import create_chunks


def build_chunks(documents_folder: Path) -> list:
    """Load all PDFs and convert them into identifiable chunks."""

    documents = load_all_pdfs(documents_folder)

    all_chunks = []

    for document in documents:
        text_chunks = create_chunks(document["text"])

        for index, chunk_text in enumerate(text_chunks):
            chunk = {
                "chunk_id": f"{document['source']}_chunk_{index + 1}",
                "source": document["source"],
                "text": chunk_text
            }

            all_chunks.append(chunk)

    return all_chunks
