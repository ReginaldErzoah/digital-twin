---
title: Reginald 2.0
emoji: 🤖
colorFrom: blue
colorTo: gray
sdk: gradio
sdk_version: 6.33.1
app_file: app.py
pinned: false
---

# Reginald 2.0

**A Personal AI Assistant Powered by Retrieval-Augmented Generation (RAG)**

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
| Gradio | Interactive chatbot interface |
| python-dotenv | Environment variable management |
| uv | Dependency and environment management |
| Pytest | Automated testing |
| Ruff | Code quality and linting |
| Hugging Face Spaces | Application hosting |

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
├── app.py                    # Hugging Face Spaces entry point
│
├── data/
│   └── knowledge.md          # Personal knowledge base
│
├── src/
│   └── digital_twin/
│       ├── __init__.py
│       ├── app.py            # Internal application entry point
│       ├── chat.py           # Gradio interface and chat handling
│       ├── document_loader.py
│       ├── chunker.py
│       ├── embeddings.py
│       ├── vector_store.py
│       ├── retriever.py
│       ├── generator.py
│       └── rag_pipeline.py
│
├── tests/                    # Automated tests
│
├── chroma_db/                # Generated vector database
│
├── .env                      # Local API credentials
├── .gitignore
├── .python-version
├── pyproject.toml
├── requirements.txt          # Hugging Face dependencies
├── uv.lock
└── README.md
```

**Why are there two `app.py` files?**

They have different responsibilities:

- The root-level `app.py` prepares the knowledge base and launches the application in Hugging Face Spaces.
- `src/digital_twin/app.py` provides the internal application entry point by importing and launching the Gradio interface.

This separation keeps deployment-specific initialization outside the core application package.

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

The application also handles temporary AI service errors through the chat handler.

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
uv run python -m digital_twin.app
```

This launches the internal Gradio application.

Alternatively, run the deployment entry point locally:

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

## 11. Deployment

Reginald 2.0 is designed for deployment using [Hugging Face Spaces](https://huggingface.co/spaces).

The application uses the Gradio SDK.

### Deployment Configuration

The root-level `app.py` is the deployment entry point.

The repository README contains the Hugging Face Space metadata specifying:

- Space title.
- Gradio SDK.
- Gradio SDK version.
- Application entry-point filename.

### Dependencies

Hugging Face installs additional dependencies from `requirements.txt`.

Gradio is supplied by the Gradio Space environment.

### API Secrets

The Gemini API key must be configured in:

**Space Settings → Variables and secrets → New secret**

Use:

```text
Name: GEMINI_API_KEY
Value: Your Gemini API key
```

Do not include `.env` or API credentials in the public repository.

### Knowledge Base Initialization

On startup, the application checks whether the ChromaDB collection contains records.

- If the collection is empty, it loads the Markdown knowledge base, generates embeddings, and indexes the content.
- If records already exist, it reuses the existing collection.

The Space's local filesystem should not be treated as permanent storage. If the container is recreated and the vector database is lost, the application can rebuild it from `knowledge.md`.

**Hosting note:** Hugging Face hardware availability and free-tier eligibility depend on account and Space requirements. The application does not require GPU computation for its current Gemini API and ChromaDB workflow.

## 12. Security and Privacy Considerations

The knowledge base contains personal and professional information.

Before making the Space public:

- Review `data/knowledge.md` and remove information that should not be publicly accessible.
- Do not include passwords, API keys, or private credentials.
- Keep `.env` out of source control.
- Configure API credentials using Hugging Face Secrets.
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

## 16. License

This project is distributed under the license included in the repository.

---

**Reginald 2.0 - A personal knowledge assistant built with Python, Gemini, ChromaDB, and Gradio.**