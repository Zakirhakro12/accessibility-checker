# Accessibility Checker

Enter a web address. The app tests the page in a real browser, finds accessibility problems,
and explains how to fix each one with a link to the official WCAG rule.

## How it works

```
React  -->  FastAPI  -->  Playwright + axe-core    find the problems
               |
               +------->  PostgreSQL + pgvector    save scans, find the WCAG note
               |
               +------->  Redis                    is there a saved AI answer?
               |
               +------->  AI model                 explain the fix
```

- **axe-core finds the problems.** The AI does not decide what is wrong.
- **RAG explains them.** The app finds the matching WCAG note and gives it to the AI model.
- **The link to the rule comes from the database,** not from the AI.
- **AI answers are saved in Redis** for 7 days, so the same problem is explained at once.
- **If the AI model cannot write an answer,** the app shows the stored note.
- **There is no score,** because WCAG has no official one.

## Tools

| Part | Tools |
| --- | --- |
| Frontend | React, Vite |
| Backend | FastAPI, SQLAlchemy (ORM), Pydantic |
| Scanner | Playwright, axe-core |
| Database | PostgreSQL with pgvector |
| Cache | Redis |
| Containers | Docker Compose, nginx |
| AI answers | gpt-6-luna through Experiential Labs (OpenAI Python SDK) |
| Embeddings | Google Gemini (gemini-embedding-2) |

## Folders

```
backend/app/
  controllers/    receive HTTP requests
  services/       decide what must happen, and the cache
  repositories/   database queries
  models/         database tables (ORM)
  dto/            the shape of data going in and out
  mappers/        copy models into DTOs
  scanner/        open the page and run axe-core
  rag/            chunks, embeddings, search, AI model
  knowledge/      short WCAG notes in Markdown
frontend/src/
  api/            all requests to the backend
  components/     one file for each part of the screen
```

## Run with Docker (easiest)

You need Docker Desktop (running), a [Gemini API key](https://aistudio.google.com/apikey) and an
Experiential Labs API key. Start each command in the project folder.

1. Copy `backend/.env.example` to `backend/.env` and write your two keys in it.
2. Start the app. The first time downloads more than 1 GB.

   ```
   docker compose up -d --build
   ```

3. Load the WCAG notes, only the first time:

   ```
   docker compose exec backend python -m app.setup_knowledge
   ```

4. Open http://localhost:8080 and scan `http://frontend/demo.html`, a page with mistakes on purpose,
   or any public website.

Stop the app with `docker compose down`. Your saved scans stay.

## Run without Docker for the app (for development, on Windows)

You need Python 3.11 or newer, Node.js and Docker Desktop (running). Use PowerShell and start each
block in the project folder.

**1. Start PostgreSQL and Redis**

```powershell
docker compose up -d postgres redis
```

**2. Prepare the backend (only once)**

You need two API keys: one from [Google AI Studio](https://aistudio.google.com/apikey) for the
embeddings, and one from Experiential Labs for the answers. Create the file `backend/.env`:

```
GEMINI_API_KEY=your-gemini-key
EXPLABS_API_KEY=your-experiential-labs-key
```

Without the second key, the app shows the stored notes.

```powershell
cd backend
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m playwright install chromium
.venv\Scripts\python -m app.setup_knowledge
```

**3. Start the backend (window 1)**

```powershell
cd backend
.venv\Scripts\python -m uvicorn app.main:app
```

**4. Start the frontend (window 2)**

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open http://127.0.0.1:5173 and scan `http://127.0.0.1:5173/demo.html`, a page with mistakes on
purpose. The API has its own test page at http://127.0.0.1:8000/docs.

## Limits and next steps

- Automated tests find only part of all accessibility problems. A person must still test the page.
- Content inside iframes, and pages that need a login, are not tested.
- The WCAG notes are short summaries. The links lead to the official text.
- Next: automatic tests, a queue for scans, and blocking private addresses before the app goes online.

axe-core is made by Deque Systems and used under the Mozilla Public License 2.0.
