from pydantic import BaseModel, Field
from google.genai import types

from rag_assignment_05.embedder import client
from rag_assignment_05.search import search_chunks


class Citation(BaseModel):
    source: str = Field(description="Original PDF filename")
    chunk_id: str = Field(description="Unique source chunk ID")


class RAGAnswer(BaseModel):
    answer: str = Field(description="Answer based only on retrieved documents")
    citations: list[Citation] = Field(
        description="Sources supporting the answer"
    )


def answer_question(question: str) -> RAGAnswer:
    """Retrieve relevant chunks and generate a cited answer."""

    # Step 1: Retrieve the five most relevant chunks
    retrieved_chunks = search_chunks(
        question,
       vector_file="data/vectors.json",
        top_k=5
    )

    # Step 2: Prepare retrieved information for Gemini
    context = ""

    for chunk in retrieved_chunks:
        context += (
            f"\nSOURCE: {chunk['source']}\n"
            f"CHUNK_ID: {chunk['chunk_id']}\n"
            f"TEXT: {chunk['text']}\n"
        )

    # Step 3: Give Gemini strict answering instructions
    prompt = f"""
You are a Local SEO document-based question-answering assistant.

Answer the user's question using ONLY the retrieved document excerpts below.

Rules:
1. Do not use outside knowledge.
2. Do not invent facts or citations.
3. Cite the source filename and chunk ID supporting your answer.
4. If the documents do not contain sufficient evidence,
   return exactly "I don't know." as the answer.
5. If you don't know, return an empty citations list.

RETRIEVED DOCUMENT EXCERPTS:
{context}

USER QUESTION:
{question}
"""

    # Step 4: Generate a structured answer
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=RAGAnswer,
            temperature=0.2
        )
    )

    # Step 5: Validate Gemini's structured response
    result = RAGAnswer.model_validate_json(response.text)

    # Step 6: Ensure citations refer to retrieved chunks
    allowed_citations = {
        (chunk["source"], chunk["chunk_id"])
        for chunk in retrieved_chunks
    }

    for citation in result.citations:
        if (citation.source, citation.chunk_id) not in allowed_citations:
            raise ValueError(
                f"Invalid citation: {citation.chunk_id}"
            )

    return result
