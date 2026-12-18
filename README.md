# Local SEO RAG System

## Project Overview

This project implements a Retrieval-Augmented Generation (RAG) system over 10 PDF documents related to Local SEO and citation building.

The system allows users to ask questions about the documents and receive answers supported by relevant source citations.

It uses Google Gemini for text embeddings and answer generation, and NumPy for cosine similarity calculations.

## Features

- Loads and extracts text from PDF documents.
- Splits documents into overlapping text chunks.
- Generates embeddings using Gemini Embedding.
- Stores document chunks and their embeddings in a JSON vector store.
- Retrieves the five most relevant chunks using cosine similarity.
- Generates answers using only retrieved document content.
- Provides source filenames and chunk IDs as citations.
- Returns "I don't know." when the documents do not contain sufficient information.

## Project Structure

```text
RAG Assignmnt #05/
├── Documents/
├── data/
│   └── vectors.json
├── src/
│   └── rag_assignment_05/
│       ├── loader.py
│       ├── chunker.py
│       ├── indexer.py
│       ├── embedder.py
│       ├── vector_store.py
│       ├── search.py
│       └── answer.py
├── ask.py
├── examples.md
├── README.md
├── .env
├── .gitignore
└── pyproject.toml
```

## Requirements

- Python 3.12 or later
- uv package manager
- Google Gemini API key

## Installation

Install project dependencies:

```bash
uv sync
```

Create a `.env` file in the project root and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never share or commit your API key.

## Running the Application

Ask a question using:

```bash
uv run ask.py "What is NAP consistency in local SEO?"
```

The application retrieves relevant document chunks and generates an answer with citations.

## Chunking Strategy

The project uses character-based text chunking.

- Chunk size: 800 characters
- Chunk overlap: 150 characters

The 800-character chunk size provides a manageable amount of context for retrieval. The 150-character overlap helps preserve information that might otherwise be separated across chunk boundaries.

## Retrieval Method

The system uses cosine similarity to compare the question embedding with stored document embeddings.

It retrieves the top 5 most relevant chunks and sends them to Gemini for answer generation.

## Answer Generation and Citations

Gemini generates structured answers containing:

- Answer
- Source PDF filename
- Unique chunk ID

The system validates citations against the retrieved chunks.

If sufficient supporting information is unavailable, it returns:

"I don't know."

## Documents Used

The system uses 10 PDF documents covering:

1. GMB Class Outline
2. Niche Research Criteria
3. Keyword Research
4. On-Page SEO for Small Businesses
5. Content Writing
6. Citation Building for Local SEO
7. Advanced Citation Building Strategies for 2026
8. Two Types of Local Citations
9. Hyperlink Building
10. Off-Page SEO in 2026

## Example Questions

See `examples.md` for sample questions, answers, citations, and the refusal test.

## Security

API keys and private documents should not be committed to the public GitHub repository.