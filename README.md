
# Finnish Language Learning Studio

A local-first Finnish learning platform for CEFR A1–C1. It includes a React + TypeScript frontend, FastAPI backend, SQLite progress storage, sample lessons and vocabulary, quizzes, flashcards, and browser-based speech tools.

## Requirements
- Windows 10/11
- Python 3.11 (recommended; Python 3.12 also supported)
- Node.js 20+ and npm

## Quick start (Windows)
1. Extract this ZIP to a folder such as `C:\Users\YourName\Desktop\Finnish_Language_Studio`.
2. Double-click `START_FINNISH_STUDIO.bat`.
3. The launcher creates a Python virtual environment, installs backend packages, installs frontend packages if needed, starts both services, and opens the app at http://localhost:5173.

To stop, double-click `STOP_FINNISH_STUDIO.bat` or close the launcher window.

## Manual start
Backend (from project root):
```powershell
cd backend
py -3.11 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
Frontend (second terminal, from project root):
```powershell
cd frontend
npm install
npm run dev
```

## Features included
- CEFR A1, A2, B1, B2 and C1 learning paths
- Lesson library with learning objectives, explanations and examples
- Vocabulary browser and flashcards
- Multiple-choice practice with immediate feedback
- Progress tracking saved to SQLite via the API
- Finnish pronunciation using browser text-to-speech where available
- Optional speech recognition where supported by the browser
- Responsive dashboard and learner interface

## Important content note
This ZIP is a working starter platform, not a complete textbook or a certified CEFR course. The included lessons and vocabulary are starter material. Expand each level with reviewed Finnish content, native-speaker audio, and assessment before using it as a formal proficiency measure.

## Online deployment
See `docs/DEPLOYMENT.md`. Suggested architecture:
- Frontend: Vercel (Vite)
- Backend: Render (FastAPI)
- Database: SQLite for local development. For production/multiple users, replace with managed PostgreSQL and configure persistent storage.
- Set `VITE_API_URL` in Vercel to your deployed backend URL.
- Set `CORS_ORIGINS` in Render to your Vercel domain(s), comma-separated.

## API
- `GET /api/health`
- `GET /api/courses`
- `GET /api/lessons?level=A1`
- `GET /api/lessons/{lesson_id}`
- `GET /api/vocabulary?level=A1`
- `GET /api/progress`
- `POST /api/progress`
- `GET /api/quiz/{lesson_id}`

API docs: http://localhost:8000/docs
