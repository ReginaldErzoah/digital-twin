# Reginald 2.0

**A Personal AI Assistant Powered by Retrieval-Augmented Generation (RAG)**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Render-46E3B7?logo=render&logoColor=white)](https://digital-twin-so2t.onrender.com/)
[![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Gradio](https://img.shields.io/badge/Interface-Gradio-orange?logo=gradio&logoColor=white)](https://www.gradio.app/)
[![License](https://img.shields.io/badge/License-See%20LICENSE-lightgrey)](LICENSE)

**Live application:** https://digital-twin-so2t.onrender.com/

Reginald 2.0 is a Retrieval-Augmented Generation (RAG) application that allows visitors to interact with a personal knowledge base through natural-language questions.

It retrieves relevant information from a structured knowledge base and uses a Large Language Model (LLM) to generate context-grounded responses.

The project demonstrates how to build a practical RAG application using Python, vector search, embeddings, and generative AI without relying on high-level RAG frameworks such as LangChain or LlamaIndex.

## 1. Project Objectives

The project aims to:

- Build a functional RAG application using Python.
- Understand the individual components of a RAG pipeline.
- Retrieve relevant information using semantic similarity.
- Generate responses grounded in retrieved knowledge.
- Reduce hallucinations by restricting responses to available context.
- Expose the assistant through an interactive web interface.
- Deploy the application so visitors can interact with it online.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Core application development |
| Google Gemini | Text embeddings and response generation |
| ChromaDB | Vector storage and similarity search |
| Gradio 6.33.1 | Interactive chatbot interface |
| python-dotenv | Local environment variable management |
| uv | Dependency and environment management |
| Pytest | Automated testing |
| Ruff | Code quality and linting |
| Render | Cloud application hosting |
| Git and GitHub | Version control and source code hosting |

## 3. System Architecture

The application consists of two primary workflows:

1. **Knowledge ingestion:** Converts the knowledge document into searchable vector representations.
2. **Question answering:** Retrieves relevant information and generates responses based on the retrieved context.

### Architecture Diagram

```mermaid
flowchart TB

    subgraph INGESTION["1. Knowledge Ingestion Pipeline"]
        direction TB
        DOC["knowledge.md<br/>Personal and Professional Information"]
        LOADER["Document Loader<br/>Read Document Content"]
        CHUNKER["Text Chunker<br/>Split Content into Chunks"]
        EMBED_DOC["Gemini Embedding API<br/>Generate Document Embeddings"]

        DOC --> LOADER
        LOADER --> CHUNKER
        CHUNKER --> EMBED_DOC
    end

    subgraph STORAGE["2. Vector Storage"]
        CHROMA[("ChromaDB<br/>Persistent Vector Database")]
        RECORDS["Text Chunks<br/>Embeddings<br/>Metadata"]
        CHROMA --- RECORDS
    end

    EMBED_DOC -->|"Document Vectors"| CHROMA

    subgraph QUESTION["3. Question and Retrieval Pipeline"]
        VISITOR["Visitor<br/>Natural Language Question"]
        GRADIO["Gradio Interface"]
        CHAT["Chat Handler"]
        PIPELINE["RAG Pipeline"]
        EMBED_QUERY["Gemini Embedding API<br/>Generate Query Embedding"]
        RETRIEVER["Retriever<br/>Find Relevant Chunks"]

        VISITOR --> GRADIO
        GRADIO --> CHAT
        CHAT --> PIPELINE
        PIPELINE --> EMBED_QUERY
        EMBED_QUERY --> RETRIEVER
    end

    RETRIEVER -->|"Similarity Search"| CHROMA
    CHROMA -->|"Relevant Chunks"| RETRIEVER

    subgraph GENERATION["4. Response Generation"]
        PROMPT["Prompt Construction<br/>Question + Retrieved Context"]
        LLM["Gemini LLM<br/>Generate Grounded Answer"]
        RESPONSE["Response Handling<br/>Insufficient Context and Errors"]

        PROMPT --> LLM
        LLM --> RESPONSE
    end

    RETRIEVER -->|"Retrieved Context"| PROMPT
    PIPELINE -->|"Original Question"| PROMPT
    RESPONSE --> CHAT
    CHAT --> GRADIO
    GRADIO -->|"Display Answer"| VISITOR
```

## 4. Architecture Components

| Component | Responsibility |
|---|---|
| Knowledge Base | Stores personal and professional information in Markdown. |
| Document Loader | Reads the knowledge document. |
| Text Chunker | Divides document content into manageable chunks while retaining section headings. |
| Gemini Embedding API | Converts document chunks and user questions into numerical vectors. |
| ChromaDB | Stores embeddings, text chunks, and metadata. |
| Retriever | Searches for relevant knowledge using vector similarity. |
| Prompt Construction | Combines retrieved context, the original question, and response instructions. |
| Gemini LLM | Generates natural-language responses using the supplied context. |
| RAG Pipeline | Coordinates retrieval and response generation. |
| Chat Handler | Processes messages and manages conversation history. |
| Gradio | Provides the interactive chatbot interface. |
| Pytest | Tests application components and pipeline behaviour. |
| Ruff | Checks code quality and formatting. |

## 5. Project Structure

```text
digital-twin/
│
├── app.py                    # Application and deployment entry point
│
├── data/
│   └── knowledge.md          # Personal knowledge base
│
├── src/
│   └── digital_twin/
│       ├── __init__.py
│       ├── chat.py            # Gradio interface and chat handling
│       ├── document_loader.py # Document loading
│       ├── chunker.py         # Text chunking
│       ├── embeddings.py      # Gemini embedding integration
│       ├── vector_store.py    # ChromaDB operations
│       ├── retriever.py       # Semantic retrieval
│       ├── generator.py       # Gemini response generation
│       └── rag_pipeline.py    # RAG orchestration
│
├── tests/                    # Automated tests
│
├── chroma_db/                # Generated vector database (runtime)
│
├── .env                      # Local API credentials (not committed)
├── .gitignore
├── .python-version
├── pyproject.toml
├── requirements.txt          # Deployment dependencies
├── uv.lock
└── README.md
```

The root-level `app.py` serves as the application's entry point.

It initializes the knowledge base and launches the Gradio interface imported from `digital_twin.chat`.

The application logic remains organized inside the `digital_twin` package, keeping deployment initialization separate from the individual RAG components.

The `chroma_db/` directory is generated at runtime and is excluded from version control.

## 6. Request Lifecycle

### 6.1 Knowledge Ingestion

Before visitors can ask questions, the application needs a searchable knowledge base.

1. Load `data/knowledge.md`.
2. Extract the document content.
3. Split the content into smaller chunks.
4. Generate document embeddings using Gemini.
5. Store the text, embeddings, and metadata in ChromaDB.

The deployment entry point initializes the knowledge base when the vector collection is empty.

### 6.2 Question Processing

When a visitor submits a question:

1. Gradio receives the question.
2. The chat handler passes it to the RAG pipeline.
3. Gemini generates an embedding for the question.
4. The retriever searches ChromaDB for relevant chunks.
5. The retrieved information is passed to the response generator.

### 6.3 Response Generation

The generator constructs a prompt containing:

- The visitor's original question.
- The retrieved knowledge.
- Instructions governing the assistant's behaviour.

Gemini generates a response using the supplied context.

If no relevant information is retrieved, the application returns:

> I don't have enough information to answer that question.

The application also handles AI service errors through the chat handler.

## 7. Key Technical Decisions and Rationale

| Decision | Reason |
|---|---|
| Build the RAG pipeline using Python | Provides direct experience implementing retrieval, embeddings, prompting, and orchestration. |
| Avoid LangChain and LlamaIndex | Keeps the underlying RAG workflow transparent and easier to understand, debug, and customize. |
| Use Markdown as the knowledge source | Makes information easy to read, edit, maintain, and version-control. |
| Use document chunking | Allows retrieval to operate on smaller, more focused sections rather than entire documents. |
| Use Gemini embeddings | Converts text into semantic vector representations for similarity-based retrieval. |
| Use ChromaDB | Provides persistent vector storage and built-in similarity search without requiring a separate vector database service. |
| Use cosine similarity | Measures the directional similarity between document and query embeddings. |
| Use separate query and document embedding task types | Aligns embedding generation with the intended retrieval operation. |
| Use 768-dimensional embeddings | Provides a consistent embedding size for document and query vectors while reducing storage compared with larger output dimensions. |
| Use metadata | Retains section headings and chunk indexes to provide useful context during retrieval. |
| Use a low generation temperature | Encourages more consistent and less speculative responses. |
| Use a system instruction | Establishes grounding rules and defines the assistant's behaviour. |
| Use Gradio | Provides a straightforward interactive interface without building a separate frontend. |
| Use environment variables for credentials | Prevents API keys from being hardcoded into application files. |
| Use uv | Provides fast and reproducible Python dependency management. |
| Use Pytest and Ruff | Supports automated verification and consistent code quality. |
| Use Render | Provides a straightforward way to deploy the Python application as a publicly accessible web service. |

## 8. Design Principles

### Grounded Responses

The knowledge base is the source of truth. The language model should not invent personal or professional information that is absent from the retrieved context.

### Separation of Responsibilities

Each module has a defined responsibility. Document loading, chunking, embedding, storage, retrieval, generation, and interface handling are implemented separately.

### Persistent Vector Storage

ChromaDB stores the indexed knowledge locally in `chroma_db/`, allowing the application to reuse the index rather than regenerate embeddings every time it starts.

### Configuration Security

API credentials are supplied through environment variables and must not be committed to source control.

### Testability

Application components are separated so that individual behaviours can be tested independently, including retrieval and generation orchestration.

## 9. Getting Started Locally

### Prerequisites

- Python 3.12 or later.
- [uv](https://docs.astral.sh/uv/).
- A Google Gemini API key.

### Clone the Repository

```bash
git clone https://github.com/ReginaldErzoah/digital-twin.git

cd digital-twin
```

### Install Dependencies

```bash
uv sync
```

### Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Obtain an API key through [Google AI Studio](https://aistudio.google.com/).

Never commit your actual API key.

### Run the Application

```bash
uv run python app.py
```

The root-level entry point initializes the knowledge base before launching Gradio.

Open the local URL printed in your terminal.

## 10. Testing and Code Quality

Run the automated test suite:

```bash
uv run pytest
```

Run Ruff:

```bash
uv run ruff check src tests app.py
```

To automatically fix supported linting issues:

```bash
uv run ruff check src tests app.py --fix
```

**Note:** Tests that make live Gemini API requests may consume API quota. Mock external API calls when testing application logic wherever possible.

## 11. Deployment on Render

Reginald 2.0 is deployed as a Python web service on [Render](https://render.com/).

**Live application:** https://digital-twin-so2t.onrender.com/

### Deployment Configuration

The Render service uses the following configuration:

| Setting | Value |
|---|---|
| Service type | Web Service |
| Language | Python 3 |
| Branch | `main` |
| Root directory | Repository root |
| Build command | `pip install -r requirements.txt` |
| Start command | `python app.py` |
| Instance type | Free |

### Environment Variables

The Gemini API key is configured through the Render dashboard.

Navigate to:

**Render Dashboard → Your Web Service → Environment**

Add:

```text
Key: GEMINI_API_KEY
Value: Your Gemini API key
```

The API key must never be committed to the public repository.

### Application Startup

When Render starts the service:

1. It installs the dependencies specified in `requirements.txt`.
2. It executes the root-level `app.py`.
3. The application loads the environment configuration.
4. It checks whether the ChromaDB collection contains records.
5. If the collection is empty, it loads the knowledge document, generates embeddings, and indexes the content.
6. If records already exist, it reuses the existing collection.
7. Gradio launches using the port supplied by Render.

### Hosting Considerations

The application currently uses Render's free web service.

Free instances may spin down after periods of inactivity, so the first request after inactivity can take longer while the service starts.

The local filesystem of a free instance is ephemeral. This means the generated ChromaDB index should not be treated as permanent storage.

If the service restarts and the vector database is lost, the application can rebuild the index from `data/knowledge.md`. This requires Gemini API access and may consume embedding quota.

For production use, persistent storage or an externally managed vector database would be worth considering.

## 12. Security and Privacy Considerations

The knowledge base contains personal and professional information.

Before making the application publicly accessible:

- Review `data/knowledge.md` and remove information that should not be publicly accessible.
- Do not include passwords, API keys, or private credentials.
- Keep `.env` out of source control.
- Configure API credentials using Render environment variables.
- Be aware that visitors can ask questions about information contained in the public knowledge base.
- Apply appropriate API usage limits and monitor Gemini consumption.

A public chatbot should be treated as a public interface to its underlying knowledge base.

## 13. Current Limitations

The current implementation has several limitations:

- Responses depend on the quality and completeness of the knowledge base.
- Retrieval quality depends on chunking, embedding quality, and similarity search.
- Gemini API availability, quotas, and rate limits affect response generation.
- The current knowledge ingestion process indexes the knowledge base when the collection is empty; it does not automatically detect and update every change to an existing index.
- ChromaDB persistence on hosted infrastructure depends on the hosting environment's storage lifecycle.
- The application does not currently provide an administrative interface for editing or managing the knowledge base.
- Render's free service may experience cold starts after inactivity.

## 14. Future Improvements

Potential areas for further development include:

- Improved document versioning and automatic re-indexing.
- Retrieval evaluation and relevance scoring.
- Better handling of ambiguous questions.
- Conversation memory and contextual follow-up questions.
- More comprehensive API error handling and retry strategies.
- Usage monitoring and request limits.
- Automated deployment and continuous integration.
- Evaluation of response faithfulness and retrieval quality.
- Persistent vector storage for more reliable hosted deployments.

## 15. Learning Outcomes

This project provides practical experience with:

- Python application architecture.
- Document processing and text chunking.
- Embedding models and vector representations.
- Vector databases and semantic search.
- Retrieval-Augmented Generation.
- Prompt engineering and grounded generation.
- API integration and environment configuration.
- Automated testing and code quality.
- Deployment of AI applications.
- Cloud application hosting.

## 16. License

This project is distributed under the license included in the repository.

---

**Reginald 2.0 — A personal knowledge assistant built with Python, Gemini, ChromaDB, and Gradio.**