
The Digital Twin is a Retrieval-Augmented Generation (RAG) application. It retrieves relevant information from a personal knowledge base and uses a Large Language Model (LLM) to generate context-grounded responses.

### Project Structure

digital-twin/
│
├── data/
│   └── knowledge.md
│
├── chroma_db/              # Generated automatically
│
├── src/
│   └── digital_twin/
│       ├── __init__.py
│       ├── config.py
│       ├── document_loader.py
│       ├── chunker.py
│       ├── embeddings.py
│       ├── vector_store.py
│       ├── retriever.py
│       ├── generator.py
│       ├── rag_pipeline.py
│       ├── chat.py
│       └── app.py
│
├── tests/
│
├── .env
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md

### Architecture Diagram

```mermaid
flowchart TB

    subgraph INGESTION["1. Knowledge Ingestion Pipeline"]
        direction TB
        DOC["knowledge.md<br/>Personal and Professional Information"]
        LOADER["Document Loader<br/>Read and extract document content"]
        CHUNKER["Text Chunker<br/>Split content into manageable chunks"]
        EMBED_DOC["Gemini Embedding API<br/>Generate document embeddings"]
        
        DOC --> LOADER
        LOADER --> CHUNKER
        CHUNKER --> EMBED_DOC
    end

    subgraph STORAGE["2. Vector Storage"]
        direction TB
        CHROMA[("ChromaDB<br/>Persistent Vector Database")]
        RECORDS["Stored Records<br/>Text Chunks + Embeddings + Metadata"]
        CHROMA --- RECORDS
    end

    EMBED_DOC -->|"Document vectors"| CHROMA

    subgraph QUESTION["3. User Question and Retrieval Pipeline"]
        direction TB
        VISITOR["Visitor<br/>Natural Language Question"]
        GRADIO["Gradio Interface"]
        CHAT["Chat Handler"]
        PIPELINE["RAG Pipeline"]
        EMBED_QUERY["Gemini Embedding API<br/>Generate Query Embedding"]
        RETRIEVER["Retriever<br/>Find Relevant Knowledge Chunks"]
        
        VISITOR --> GRADIO
        GRADIO --> CHAT
        CHAT --> PIPELINE
        PIPELINE --> EMBED_QUERY
        EMBED_QUERY --> RETRIEVER
    end

    RETRIEVER -->|"Similarity Search"| CHROMA
    CHROMA -->|"Relevant Chunks"| RETRIEVER

    subgraph GENERATION["4. Response Generation"]
        direction TB
        PROMPT["Prompt Construction<br/>Question + Retrieved Context + Instructions"]
        LLM["Gemini LLM<br/>Generate Context-Grounded Answer"]
        RESPONSE["Response Validation<br/>Handle Insufficient Context"]
        
        PROMPT --> LLM
        LLM --> RESPONSE
    end

    RETRIEVER -->|"Retrieved Context"| PROMPT
    PIPELINE -->|"Original Question"| PROMPT
    RESPONSE --> CHAT
    CHAT --> GRADIO
    GRADIO -->|"Display Answer"| VISITOR

    subgraph SUPPORT["5. Supporting Components"]
        direction TB
        CONFIG["Configuration<br/>Environment Variables and API Keys"]
        ENV[".env<br/>GEMINI_API_KEY"]
        TESTS["Pytest<br/>Component and Pipeline Tests"]
        LINT["Ruff<br/>Code Quality and Linting"]
        PERSIST["chroma_db/<br/>Local Persistent Storage"]
        
        ENV --> CONFIG
        CONFIG -.-> EMBED_DOC
        CONFIG -.-> EMBED_QUERY
        CONFIG -.-> LLM
        CHROMA --- PERSIST
        TESTS -.-> INGESTION
        TESTS -.-> QUESTION
        TESTS -.-> GENERATION
        LINT -.-> QUESTION
    end

    classDef source fill:#e8f1ff,stroke:#3973ac,color:#172b4d
    classDef processing fill:#e8f5e9,stroke:#388e3c,color:#1b4332
    classDef storage fill:#fff3cd,stroke:#b8860b,color:#5c4500
    classDef interface fill:#f3e8ff,stroke:#805ad5,color:#44337a
    classDef support fill:#f1f3f5,stroke:#6c757d,color:#343a40

    class DOC,VISITOR source
    class LOADER,CHUNKER,EMBED_DOC,EMBED_QUERY,RETRIEVER,PROMPT,LLM,RESPONSE processing
    class CHROMA,RECORDS,PERSIST storage
    class GRADIO,CHAT,PIPELINE interface
    class CONFIG,ENV,TESTS,LINT support
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Knowledge Base | Stores personal and professional information in Markdown. |
| Document Loader | Reads the knowledge document. |
| Text Chunker | Divides the document into smaller, meaningful sections. |
| Gemini Embedding API | Converts document chunks and user questions into numerical vectors. |
| ChromaDB | Stores embeddings, text chunks and metadata for retrieval. |
| Retriever | Finds knowledge chunks relevant to a visitor's question. |
| Prompt Construction | Combines the visitor's question, retrieved context and response instructions. |
| Gemini LLM | Generates a natural-language response grounded in retrieved information. |
| Gradio | Provides the interactive chatbot interface. |
| Configuration | Manages API keys and application settings securely. |
| Pytest and Ruff | Support automated testing and code quality. |

### Request Lifecycle

1. **Ingestion:** The application loads `knowledge.md`, splits its content into chunks, generates embeddings and stores them in ChromaDB.
2. **Question:** A visitor submits a natural-language question through Gradio.
3. **Retrieval:** The application embeds the question and searches ChromaDB for relevant knowledge chunks.
4. **Generation:** Retrieved context and the original question are passed to Gemini through a carefully constructed prompt.
5. **Response:** The LLM generates an answer grounded in the retrieved information. If sufficient context is unavailable, the application should avoid inventing an answer.
6. **Display:** Gradio presents the generated response to the visitor.

> **Design principle:** The knowledge base is the source of truth. The LLM should answer using retrieved information rather than inventing personal or professional details.
