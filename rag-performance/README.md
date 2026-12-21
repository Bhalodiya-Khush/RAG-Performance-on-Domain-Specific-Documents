# RAG Performance on Domain-Specific Documents

This project compares document-grounded and general question answering across Legal, Medical, and Technology domains.

## Approaches

- LLM without RAG
- Basic RAG
- Optimized RAG with hybrid retrieval and reranking
- Fine-Tuned RAG using one Llama model and domain-specific LoRA adapters

## Fine-Tuning Datasets

- Legal: CUAD
- Medical: PubMedQA
- Technology: IBM TechQA

## Technology Stack

React/Vite, FastAPI, LangChain, ChromaDB, Sentence Transformers, PyMuPDF, BM25, Gemini, Llama, Hugging Face Transformers, PEFT/LoRA, PyTorch, MongoDB, RAGAS, Recharts, and Pytest.

## Project Structure

- `backend/`: FastAPI application, RAG placeholders, evaluation, and tests
- `frontend/`: React and Vite interface
- `fine_tuning/`: Dataset preparation, training, adapters, and training configuration
- `data/`: Upload and processed data directories
- `storage/chromadb/`: Local vector database
- `results/` and `logs/`: Generated evaluation output and logs

## Windows Setup

```powershell
cd rag-performance
py -3.11 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r backend/requirements.txt -r backend/requirements-dev.txt
cd frontend
npm install
```

## Linux/macOS Setup

```bash
cd rag-performance
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r backend/requirements.txt -r backend/requirements-dev.txt
cd frontend
npm install
```

## Run

Backend from the project root:

```bash
python -m uvicorn backend.app.main:app --reload --port 8000
```

Frontend:

```bash
cd frontend
npm run dev
```

- Backend: http://localhost:8000
- Swagger: http://localhost:8000/docs
- Frontend: http://localhost:5173

## Environment Variables

Copy `.env.example` to `.env` and configure the optional API credentials and model IDs. Required local startup variables can remain unset. `GOOGLE_API_KEY`, `HF_TOKEN`, `LLAMA_MODEL_ID`, MongoDB, and ChromaDB settings are optional for the initial application.
