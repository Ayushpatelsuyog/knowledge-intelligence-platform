# Local Development Setup (Windows, No Docker)

This guide gets the platform running directly on Windows without Docker. You only need to install the backing services (MySQL, Redis, etc.) natively.

## Quick Start

1. **Backend:** `cd backend && start.bat`
2. **Frontend:** `cd frontend && npm run dev`

---

## Prerequisites

| Tool | Version | Download / Install |
|------|---------|-------------------|
| Python | 3.11+ | python.org |
| Node.js | 18+ | nodejs.org |
| MySQL | 8.0 | Use XAMPP or mysql.com |
| Git | any | git-scm.com |

Optional backing services (can be skipped in early development):

| Service | Phase Needed | Windows Install |
|---------|-------------|-----------------|
| Redis | Phase 2 | Memurai or redis-windows |
| RabbitMQ | Phase 4 | Erlang + RabbitMQ installer |
| Qdrant | Phase 2 | Standalone `qdrant.exe` |
| Neo4j | Phase 2 | Neo4j Desktop |
| MinIO | Phase 1 | Standalone `minio.exe` |

---

## Step 1: Clone / Prepare

```cmd
cd D:\Xampp\htdocs\multi_rag
```

---

## Step 2: Backend Setup

### 2.1 Create Python virtual environment

```cmd
cd backend
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
```

### 2.2 Configure environment

```cmd
copy .env.example .env
```

Edit `.env` to match your local services. If you use **XAMPP MySQL**, set:

```env
DATABASE_URL=mysql+pymysql://root:@localhost:3306/app_db
MYSQL_USER=root
MYSQL_PASSWORD=
```

If you installed MySQL separately, use your credentials.

### 2.3 Create the database

Open MySQL (phpMyAdmin or MySQL shell) and run:

```sql
CREATE DATABASE app_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2.4 Run migrations (when ready)

```cmd
.venv\Scripts\alembic upgrade head
```

### 2.5 Start the backend

```cmd
start.bat
```

Or manually:

```cmd
.venv\Scripts\uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

Backend will be at: `http://localhost:8000`

Auto-generated API docs: `http://localhost:8000/docs`

---

## Step 3: Frontend Setup

```cmd
cd ..\frontend
npm install
```

### 3.1 Configure environment

```cmd
copy .env.example .env.local
```

Ensure `NEXT_PUBLIC_API_URL=http://localhost:8000`

### 3.2 Start the frontend

```cmd
npm run dev
```

Frontend will be at: `http://localhost:3000`

---

## Step 4: Install Backing Services (Per Phase)

You do not need all services on day one. Add them as you build each phase.

### MySQL (Required Phase 1)

- **Option A:** Use existing XAMPP MySQL (`localhost:3306`)
- **Option B:** Download MySQL Community Server and run `mysqld`

### MinIO (Required Phase 1)

1. Download `minio.exe` from https://min.io/download
2. Run:

```cmd
minio.exe server D:\minio-data --console-address :9001
```

3. Open `http://localhost:9001`, create bucket `app-documents`

### Redis (Required Phase 2)

1. Download Memurai or Redis for Windows
2. Run:

```cmd
redis-server.exe
```

Default port: `6379`

### Qdrant (Required Phase 2)

1. Download `qdrant.exe` from https://github.com/qdrant/qdrant/releases
2. Run:

```cmd
qdrant.exe
```

Default port: `6333`

### Neo4j (Required Phase 2)

1. Download Neo4j Community Edition or Neo4j Desktop
2. Start Neo4j, default bolt: `bolt://localhost:7687`
3. Default user/password: `neo4j` / `neo4j` (change on first login)

### RabbitMQ (Required Phase 4)

1. Install Erlang for Windows
2. Install RabbitMQ for Windows
3. Start RabbitMQ service (runs on port `5672`)
4. Management UI: `http://localhost:15672`

---

## Step 5: Optional - Install OCR Tools

For document extraction:

- **Tesseract:** Download from https://github.com/UB-Mannheim/tesseract/wiki
  - Default path: `C:\Program Files\Tesseract-OCR\tesseract.exe`
  - Update `TESSERACT_PATH` in `.env` if different

---

## Development Workflow

| Task | Command |
|------|---------|
| Start backend | `cd backend && start.bat` |
| Start frontend | `cd frontend && npm run dev` |
| Run backend tests | `cd backend && .venv\Scripts\pytest` |
| Format Python code | `cd backend && .venv\Scripts\black app/` |
| Lint Python code | `cd backend && .venv\Scripts\ruff check app/` |

---

## Troubleshooting

### `ModuleNotFoundError` on startup

Make sure virtual environment is activated:

```cmd
cd backend
.venv\Scripts\activate
```

### MySQL connection refused

- Ensure MySQL service is running (XAMPP Control Panel)
- Check `DATABASE_URL` user/password match your MySQL setup
- Create `app_db` database manually if not exists

### Port already in use

- Backend port `8000`: change in `start.bat` or uvicorn command
- Frontend port `3000`: change in `frontend/package.json` scripts

### CORS errors in browser

Ensure `CORS_ORIGINS` in backend `.env` includes `http://localhost:3000`

---

## Notes

- Docker files are kept in `backend/optional/docker/` for teams that prefer containers later.
- All service ports use defaults so multiple developers can share the same `.env.example`.
- For production, use a proper deployment guide (not this local dev file).
