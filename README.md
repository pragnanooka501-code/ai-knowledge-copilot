# AI Knowledge Copilot

A full-stack RAG-powered knowledge base: upload documents, index them with embeddings, and chat with an AI that answers from your files using Gemini.

## Tech Stack

| Layer    | Technology                                      |
|----------|-------------------------------------------------|
| Frontend | React, TypeScript, Vite, Tailwind               |
| Backend  | FastAPI (clean architecture)                    |
| Database | PostgreSQL (users, documents, chat history)     |
| Vector DB| ChromaDB                                        |
| Embeddings | Sentence-Transformers (`all-MiniLM-L6-v2`)   |
| LLM      | Google Gemini API                               |
| Auth     | JWT (Bearer tokens)                             |
| DevOps   | Docker & Docker Compose                         |

## Features

- **Auth** — Signup, login, protected routes
- **Documents** — Upload PDF, DOCX, TXT; metadata in PostgreSQL
- **Ingestion** — Text extraction → chunking → embeddings → ChromaDB
- **RAG Chat** — Question → embed → retrieve top chunks → Gemini → answer
- **Chat history** — Conversations and messages stored in PostgreSQL
- **UI** — ChatGPT-style chat interface with conversation sidebar

## RAG Pipeline

```
Upload → Extract text → Chunk → Embed (Sentence-Transformers) → ChromaDB

User question → Embed query → ChromaDB similarity search (top-k)
             → Build context prompt → Gemini API → Answer + sources
```

## Project Structure

```
ai-knowledge/
├── backend/
│   ├── app/
│   │   ├── api/                    # HTTP routes
│   │   ├── application/services/   # Business logic (RAG, chat, ingestion)
│   │   ├── core/                   # Config, DB, security
│   │   ├── domain/                 # Entities & repository interfaces
│   │   ├── infrastructure/
│   │   │   ├── embeddings/         # Sentence-Transformers
│   │   │   ├── vector/             # ChromaDB client
│   │   │   └── llm/                # Gemini API
│   │   └── main.py
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── components/chat/        # Chat UI components
│       └── pages/Chat.tsx          # ChatGPT-style interface
└── docker-compose.yml              # db + chromadb + backend + frontend
```

## Quick Start (Docker)

1. Set your Gemini API key:

```bash
# Create .env in project root (or export inline)
echo GEMINI_API_KEY=your-key-here > .env
```

2. Start all services:

```bash
docker compose up --build
```

| Service  | URL                    |
|----------|------------------------|
| Frontend | http://localhost:3000  |
| Backend  | http://localhost:8000  |
| ChromaDB | http://localhost:8001  |
| API Docs | http://localhost:8000/docs |

3. Sign up → upload documents on **Documents** → wait for **Indexed** status → ask questions on **Chat**.

## Local Development

### Prerequisites

- Node.js 20+
- Python 3.12+
- PostgreSQL 16+
- ChromaDB (via Docker: `docker run -p 8001:8000 chromadb/chroma:0.5.23`)

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate       # macOS/Linux

pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
cp .env.example .env              # set GEMINI_API_KEY, DATABASE_URL, CHROMA_*
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173

## API Endpoints

### Auth & Documents

| Method | Endpoint              | Auth | Description          |
|--------|-----------------------|------|----------------------|
| POST   | `/api/auth/signup`    | No   | Register             |
| POST   | `/api/auth/login`     | No   | Get JWT              |
| GET    | `/api/auth/me`        | Yes  | Current user         |
| GET    | `/api/documents`      | Yes  | List documents       |
| POST   | `/api/documents`      | Yes  | Upload + index       |
| DELETE | `/api/documents/{id}` | Yes  | Delete doc + vectors |

### Chat

| Method | Endpoint                              | Auth | Description              |
|--------|---------------------------------------|------|--------------------------|
| GET    | `/api/conversations`                  | Yes  | List conversations       |
| POST   | `/api/conversations`                  | Yes  | Create conversation      |
| GET    | `/api/conversations/{id}/messages`    | Yes  | Get message history      |
| POST   | `/api/conversations/{id}/messages`    | Yes  | Send message (RAG reply) |
| DELETE | `/api/conversations/{id}`           | Yes  | Delete conversation      |

## Environment Variables

| Variable         | Default                | Description                    |
|------------------|------------------------|--------------------------------|
| `DATABASE_URL`   | local postgres URL     | PostgreSQL connection          |
| `SECRET_KEY`     | —                      | JWT signing key                |
| `GEMINI_API_KEY` | —                      | **Required** for chat          |
| `GEMINI_MODEL`   | `gemini-2.0-flash`     | Gemini model name              |
| `CHROMA_HOST`    | `localhost`            | ChromaDB host                  |
| `CHROMA_PORT`    | `8001`                 | ChromaDB port                  |
| `EMBEDDING_MODEL`| `all-MiniLM-L6-v2`     | Sentence-Transformers model    |
| `CHUNK_SIZE`     | `500`                  | Characters per chunk           |
| `CHUNK_OVERLAP`  | `50`                   | Overlap between chunks         |
| `RAG_TOP_K`      | `5`                    | Chunks retrieved per query     |

## License

MIT
