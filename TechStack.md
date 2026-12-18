# Domain-Specific RAG Performance Comparison

## 1. Project Overview

This project compares **Basic RAG**, **Optimized RAG**, and **Fine-Tuned RAG** approaches and different LLMs to evaluate their performance in domain-specific question answering across Technology, Legal, and Medical domains.

Users can upload domain-related PDF documents and ask questions. The system supports both document-based and general knowledge questions through **Hybrid Question Answering**.

## 2. Supported Domains and Datasets

| Domain | Dataset |
|---|---|
| Technology | IBM TechQA |
| Legal | CUAD |
| Medical | PubMedQA |

## 3. Approaches Used

- **Basic RAG:** Retrieves relevant document chunks using vector similarity search and provides them as context to the LLM.
- **Optimized RAG:** Improves retrieval using keyword search, semantic search, hybrid search, and reranking to retrieve more relevant context.
- **Fine-Tuned RAG:** Uses a fine-tuned Llama model for domain-specific question answering, combined with retrieval when required.

## 4. Basic RAG vs Optimized RAG

| Feature | Basic RAG | Optimized RAG |
|---|---|---|
| Search method | Semantic/vector search | Keyword + semantic (hybrid) search |
| Retrieval | Direct similarity-based retrieval | Improved retrieval with filtering and reranking |
| Query processing | Direct query | Query enhancement where implemented |
| Accuracy | Depends on retrieved chunks | Aims to improve retrieval relevance |
| Complexity | Simple | More advanced |

**Keyword Search:** Keyword search matches important words or phrases in the query with words in documents. Semantic search finds conceptually similar content even when the exact words differ.

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| LangChain | RAG pipeline development |
| Hugging Face | LLMs, datasets, and fine-tuning |
| Llama | Main LLM for fine-tuning |
| Gemini | LLM for comparison and question answering |
| MongoDB | Data and metadata storage |
| ChromaDB | Vector database |
| RAGAS | RAG performance evaluation |
| Google Colab / Kaggle | Model training and experimentation |
| React | Frontend development |
| JavaScript | Frontend functionality |
| VS Code | Development environment |

## 6. Performance Evaluation

The approaches are evaluated using RAGAS metrics:

- Answer Correctness
- Faithfulness
- Answer Relevance
- Context Precision
- Context Recall

Response time is also measured as an additional performance measure.

## 7. Project Workflow

```mermaid
flowchart LR
    U[User] --> UP[PDF Upload]
    UP --> DP[Document Processing]
    DP --> C[Chunking]
    C --> E[Embedding]
    E --> V[Vector Database]
    V --> Q[User Query]
    Q --> R[Retrieval]
    R -->|Basic RAG / Optimized RAG| L[LLM]
    R -->|Fine-Tuned RAG| FT[Fine-Tuned Llama]
    L --> A[Answer Generation]
    FT --> A
```

## 8. Project Objective

The objective is to compare the performance of different RAG approaches and LLMs across Technology, Legal, and Medical domains. The project aims to identify how retrieval methods and domain-specific fine-tuning affect answer quality and efficiency.
