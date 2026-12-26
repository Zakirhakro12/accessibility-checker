# Accessibility Checker

Enter a web address. The app tests the page in a real browser, finds accessibility problems,
and explains how to fix each one with links to the official WCAG rules.

## How it works

```
React  -->  FastAPI  -->  Redis queue  -->  Worker (Playwright + axe-core)
               |                                 |
               |                                 v
               +-- RAG: find WCAG notes -->  PostgreSQL + pgvector
               +-- Gemini writes the answer, Redis remembers it
```

- **axe-core finds the problems.** The AI never decides what is wrong, so results are repeatable.
- **RAG explains them.** We look up the matching WCAG notes and give them to the AI. The app shows
  only sources that were really looked up.
- **Redis has two jobs:** a queue for scans and a cache for scans and explanations.
- **It works without an AI key.** Then it shows the stored WCAG notes.

## Tools

| Part | Tools |
| --- | --- |
| Frontend | React, Vite |
| Backend | FastAPI, SQLAlchemy (ORM), Pydantic |
| Scanner | Playwright, axe-core |
| Data | PostgreSQL with pgvector, Redis |
| AI | Google Gemini (text and embeddings) |

## Folders

```
backend/app/
  controllers/    receive HTTP requests
  services/       business rules, cache and queue
  repositories/   database queries
  models/         database tables (ORM)
  dto/            the shape of data going in and out
  mappers/        copy models into DTOs
  scanner/        browser, axe-core, score, address check
  rag/            chunks, embeddings, search, prompts, AI
  knowledge/      short WCAG notes in Markdown
  worker.py       runs scans in the background
frontend/src/
  api/            all requests to the backend
  hooks/          useScan: start a scan and wait for it
  components/     one file for each part of the screen
```

## Run it on Windows

You need Python 3.12 or newer, Node.js 22 or newer, and Docker Desktop (running).
Use PowerShell and start each block in the project folder.

**1. Start PostgreSQL and Redis**

```powershell
docker compose up -d
```

**2. Prepare the backend (only once)**

```powershell
cd backend
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m playwright install chromium
copy .env.example .env
.venv\Scripts\python -m app.setup_database
```

**3. Start the API (terminal 1)**

```powershell
cd backend
.venv\Scripts\python -m uvicorn app.main:app --reload
```

**4. Start the worker (terminal 2)**

```powershell
cd backend
.venv\Scripts\python -m app.worker
```

**5. Start the frontend (terminal 3)**

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open http://127.0.0.1:5173. The API has its own test page at http://127.0.0.1:8000/docs.

### Turn on the AI

1. Get a key at https://aistudio.google.com/apikey and put it in `backend/.env` after `GEMINI_API_KEY=`.
2. Run `.venv\Scripts\python -m app.setup_database` again, because the AI uses its own embeddings.
3. Restart the API.

### When something does not work

Open http://127.0.0.1:8000/api/health. It shows whether the database and Redis answer, and whether a
key is set. If a scan stays on "Waiting", the worker is not running.

## Tests

```powershell
cd backend
.venv\Scripts\python -m pytest
```

## Limits

- Automated tests find only part of all accessibility problems. A person must still test the page.
- The score is our own simple formula, not an official WCAG score.
- Content inside iframes, and pages that need a login, are not tested.
- The WCAG notes are short summaries. The links lead to the official text.
- Before putting this on the internet it needs user accounts, request limits, database migrations and
  `ALLOW_PRIVATE_URLS=false`.

axe-core is made by Deque Systems and used under the Mozilla Public License 2.0.
