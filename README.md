# Knowledge Intelligence Platform

A multi-tenant SaaS platform that enables organizations to create domain-specific AI extraction systems without writing extraction code. Organizations can build custom knowledge bases, upload documents, define extraction schemas and business rules, and generate structured outputs from unstructured documents using a multi-agent, multi-RAG architecture.

---

## Tech Stack

### Backend
| Technology | Purpose |
|------------|---------|
| Python 3.11+ | Core language |
| FastAPI | REST API framework |
| SQLAlchemy 2.0 + Alembic | ORM and database migrations |
| MySQL 8 | Relational database |
| Qdrant | Vector database for semantic search |
| Neo4j | Graph database for knowledge graphs |
| Redis | Cache and session storage |
| RabbitMQ | Message queue for background jobs |
| MinIO | Object storage for documents |
| LangGraph | Multi-agent workflow orchestration |
| sentence-transformers | Text embeddings |
| Pillow + pdfplumber + camelot-py | Document parsing and OCR |

### Frontend
| Technology | Purpose |
|------------|---------|
| Next.js 14 (App Router) | React framework |
| TypeScript | Type safety |
| Tailwind CSS | Styling |
| shadcn/ui | UI component primitives |
| TanStack Query (React Query) | Server state management |
| Zustand | Client state management |
| Axios | HTTP client |
| Recharts | Data visualization |

---

## Prerequisites

- Python 3.11+
- Node.js 18+
- MySQL 8 (or XAMPP MySQL)
- Git

Optional backing services (add as you build each phase):
- Redis, RabbitMQ, Qdrant, Neo4j, MinIO

---

## Quick Start

### 1. Clone the repository

```bash
git clone <repo-url>
cd knowledge-intelligence-platform
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv .venv

# Windows
.venv\Scripts\pip install -r requirements.txt

# Copy environment config
copy .env.example .env
# Edit .env to match your local MySQL credentials

# Run the server
start.bat
# OR manually:
.venv\Scripts\uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

API docs will be available at: `http://localhost:8000/docs`

### 3. Frontend Setup

```bash
cd ../frontend
npm install

# Copy environment config
copy .env.example .env.local

# Start the dev server
npm run dev
```

Frontend will be at: `http://localhost:3000`

---

## Environment Setup

### Backend `.env` (create from `.env.example`)

Key variables to configure:

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `mysql+pymysql://root:@localhost:3306/app_db` | MySQL connection |
| `SECRET_KEY` | change me | JWT signing secret |
| `REDIS_URL` | `redis://localhost:6379/0` | Redis connection |
| `RABBITMQ_URL` | `amqp://guest:guest@localhost:5672/` | RabbitMQ connection |
| `QDRANT_URL` | `http://localhost:6333` | Qdrant vector DB |
| `NEO4J_URI` | `bolt://localhost:7687` | Neo4j graph DB |
| `MINIO_ENDPOINT` | `localhost:9000` | MinIO object storage |
| `OPENAI_API_KEY` | `sk-your-openai-key` | LLM API key |

### Frontend `.env.local` (create from `.env.example`)

| Variable | Default | Description |
|----------|---------|-------------|
| `NEXT_PUBLIC_API_URL` | `http://localhost:8000` | Backend API base URL |
| `NEXT_PUBLIC_APP_URL` | `http://localhost:3000` | Frontend app URL |

---

## Local Development (No Docker)

This project is designed to run directly on your host machine. Services can be installed individually:

| Service | Install Method | Default Port |
|---------|---------------|--------------|
| MySQL | XAMPP or MySQL Community | 3306 |
| Redis | Memurai or Redis-Windows | 6379 |
| RabbitMQ | Erlang + RabbitMQ installer | 5672 |
| Qdrant | Standalone `qdrant.exe` | 6333 |
| Neo4j | Neo4j Desktop / Community | 7687 |
| MinIO | Standalone `minio.exe` | 9000 |

See `LOCAL_SETUP.md` for detailed per-service installation steps.

---

## Database Migrations

```bash
cd backend
.venv\Scripts\alembic revision --autogenerate -m "description"
.venv\Scripts\alembic upgrade head
```

---

## Testing

```bash
# Backend tests
cd backend
.venv\Scripts\pytest

# Code formatting
.venv\Scripts\black app/
.venv\Scripts\ruff check app/
```

---

## Project Structure

```
├── backend/                 # Python FastAPI backend
│   ├── app/
│   │   ├── api/v1/          # REST API routers
│   │   ├── core/            # Security, exceptions, audit
│   │   ├── db/              # SQLAlchemy models & session
│   │   ├── schemas/         # Pydantic request/response models
│   │   ├── services/        # Business logic
│   │   ├── agents/          # LangGraph agent pipeline
│   │   ├── extraction/      # OCR, table & layout extraction
│   │   ├── rag/             # Multi-RAG retrieval
│   │   ├── graph/           # Neo4j knowledge graph
│   │   ├── storage/         # MinIO file storage
│   │   ├── cache/           # Redis cache client
│   │   ├── queue/           # RabbitMQ workers
│   │   └── utils/           # Exporters, validators
│   ├── tests/               # Unit & integration tests
│   ├── alembic/             # DB migrations
│   └── optional/docker/     # Docker files (optional)
│
├── frontend/                # Next.js 14 frontend
│   ├── src/app/             # App Router pages
│   ├── src/components/      # UI components
│   ├── src/hooks/           # React hooks
│   ├── src/lib/             # API client & utilities
│   └── src/types/           # TypeScript types
│
├── COMPLETE_PRD.md          # Full product requirements document
├── LOCAL_SETUP.md           # Detailed local setup guide
└── README.md                # This file
```

---

## Deployment Notes

### Phase 1: Local Development
- Run services natively on Windows/Linux/Mac
- Use `.env` and `.env.local` for configuration
- No Docker required

### Future: Production
- Docker and Kubernetes files are available in `backend/optional/docker/`
- Same codebase supports both local and containerized deployment
- For SaaS: Kubernetes + Helm chart
- For On-Prem: Same codebase with local LLM/OCR

---

## Security

- **Never commit `.env` files** — only `.env.example` with dummy values
- Passwords hashed with Argon2id
- JWT access + refresh tokens
- AES-256 encryption at rest
- Row-level tenant isolation
- Full audit logging

---

## License

MIT
