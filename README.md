# Local SEO RAG System – RAG v0

## Project Overview

This project implements a Retrieval-Augmented Generation (RAG) system over 10 PDF documents related to Local SEO, keyword research, Google Business Profile, and citation building.

Users can ask questions about the documents and receive answers supported by relevant source citations.

The system uses Google Gemini for text embeddings and answer generation, and NumPy for cosine similarity calculations.

## Features

- Loads and extracts text from PDF documents.
- Splits documents into overlapping text chunks.
- Generates embeddings using Gemini Embedding.
- Stores document chunks and embeddings in a JSON vector store.
- Retrieves the five most relevant chunks using cosine similarity.
- Generates answers using only retrieved document content.
- Provides source filenames and unique chunk IDs as citations.
- Returns "I don't know." when documents do not contain sufficient information.
- Validates citations against retrieved chunks.

## Technologies Used

- Python 3.12
- uv package manager
- Google Gemini API
- Gemini Embedding
- NumPy
- PyPDF
- Pydantic
- python-dotenv

## Project Structure

```text
RAG-v0-Assignment-05/
├── Documents/                 # Add your 10 PDF documents here
├── data/
│   └── vectors.json           # Generated vector store
├── src/
│   └── rag_assignment_05/
│       ├── __init__.py
│       ├── loader.py
│       ├── chunker.py
│       ├── indexer.py
│       ├── embedder.py
│       ├── vector_store.py
│       ├── search.py
│       └── answer.py
├── ask.py
├── build_index.py
├── examples.md
├── README.md
├── .env                       # Local API key; not committed
├── .gitignore
├── pyproject.toml
└── uv.lock
```

## Requirements

- Python 3.12 or later
- uv package manager
- Google Gemini API key
- The 10 PDF documents used for this project

## Installation

Clone the repository:

```bash
git clone https://github.com/furrukhakram/RAG-v0-Assignment-05.git
```

Move into the project folder:

```bash
cd RAG-v0-Assignment-05
```

Install dependencies:

```bash
uv sync
```

## API Configuration

Create a `.env` file in the project root.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

## Add PDF Documents

Create a folder named `Documents` in the project root if it does not already exist.

Place the 10 Local SEO PDF documents inside this folder.

The PDF documents are not included in the public GitHub repository.

## Build the Vector Store

Before asking questions, generate the document embeddings and vector store.

Run:

```bash
uv run build_index.py
```

This script:

1. Loads all PDF documents.
2. Extracts their text.
3. Splits the text into overlapping chunks.
4. Generates embeddings using Gemini.
5. Saves the chunks and embeddings in `data/vectors.json`.

The vector store is generated locally and is not committed to GitHub.

## Running the Application

After building the vector store, ask a question:

```bash
uv run ask.py "What is NAP consistency in local SEO?"
```

The application retrieves the five most relevant document chunks and generates an answer with citations.

## Chunking Strategy

The project uses character-based text chunking.

- Chunk size: 800 characters
- Chunk overlap: 150 characters

The 800-character chunk size provides manageable context for retrieval.

The 150-character overlap helps preserve information that might otherwise be separated across chunk boundaries.

## Retrieval Method

The system uses cosine similarity to compare the question embedding with stored document embeddings.

At query time:

1. The user's question is converted into an embedding.
2. Cosine similarity is calculated against stored document vectors.
3. The five most relevant chunks are retrieved.
4. Only the retrieved document excerpts are sent to Gemini for answer generation.

## Answer Generation and Citations

Gemini generates structured answers containing:

- Answer text
- Original PDF filename
- Unique chunk ID

Pydantic validates the structured response, and the application checks that citations refer to retrieved chunks.

If the documents do not contain sufficient evidence, the system returns:

```text
I don't know.
```

with an empty citations list.

## Documents Used

The project uses 10 PDF documents covering:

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

## Example Questions and Answers

See `examples.md` for sample questions, generated answers, source citations, and the refusal test.

## Security

- API keys are excluded using `.gitignore`.
- Private PDF documents are excluded from GitHub.
- Generated vector data is excluded from GitHub.
- Each user must provide their own Gemini API key and PDF documents.

## Author

**Farrukh Akram**

GitHub: https://github.com/furrukhakram

Repository: https://github.com/furrukhakram/RAG-v0-Assignment-05