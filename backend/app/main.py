
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from pathlib import Path
import json, os, sqlite3
from typing import Optional

ROOT = Path(__file__).resolve().parent
CONTENT = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
DB_PATH = Path(os.getenv("DATABASE_PATH", str(ROOT.parent / "finnish_studio.db")))

app = FastAPI(title="Finnish Language Learning Studio API", version="1.0.0")
origins = [x.strip() for x in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            completed_lessons TEXT NOT NULL DEFAULT '[]',
            quiz_correct INTEGER NOT NULL DEFAULT 0,
            quiz_total INTEGER NOT NULL DEFAULT 0,
            study_minutes INTEGER NOT NULL DEFAULT 0
        )""")
        conn.execute("INSERT OR IGNORE INTO progress (id) VALUES (1)")

@app.on_event("startup")
def startup():
    init_db()

class ProgressUpdate(BaseModel):
    lesson_id: Optional[str] = None
    quiz_correct: int = Field(default=0, ge=0)
    quiz_total: int = Field(default=0, ge=0)
    study_minutes: int = Field(default=0, ge=0)

@app.get("/api/health")
def health():
    return {"status": "ok", "app": "Finnish Language Learning Studio"}

@app.get("/api/courses")
def courses():
    return CONTENT["courses"]

@app.get("/api/lessons")
def lessons(level: Optional[str] = None):
    data = CONTENT["lessons"]
    return [x for x in data if not level or x["level"].upper() == level.upper()]

@app.get("/api/lessons/{lesson_id}")
def lesson(lesson_id: str):
    item = next((x for x in CONTENT["lessons"] if x["id"] == lesson_id), None)
    if not item:
        raise HTTPException(status_code=404, detail="Lesson not found")
    return item

@app.get("/api/vocabulary")
def vocabulary(level: Optional[str] = None, search: Optional[str] = None):
    rows = CONTENT["vocabulary"]
    result = [{"fi": r[0], "en": r[1], "level": r[2], "category": r[3]} for r in rows]
    if level:
        order = {"A1":1,"A2":2,"B1":3,"B2":4,"C1":5}
        max_level = order.get(level.upper(), 5)
        result = [r for r in result if order.get(r["level"], 5) <= max_level]
    if search:
        q = search.casefold()
        result = [r for r in result if q in r["fi"].casefold() or q in r["en"].casefold()]
    return result

@app.get("/api/progress")
def get_progress():
    with db() as conn:
        row = conn.execute("SELECT * FROM progress WHERE id=1").fetchone()
    return {"completed_lessons": json.loads(row["completed_lessons"]), "quiz_correct": row["quiz_correct"],
            "quiz_total": row["quiz_total"], "study_minutes": row["study_minutes"]}

@app.post("/api/progress")
def update_progress(payload: ProgressUpdate):
    with db() as conn:
        row = conn.execute("SELECT * FROM progress WHERE id=1").fetchone()
        completed = json.loads(row["completed_lessons"])
        if payload.lesson_id and payload.lesson_id not in completed:
            completed.append(payload.lesson_id)
        conn.execute("""UPDATE progress SET completed_lessons=?, quiz_correct=quiz_correct+?,
            quiz_total=quiz_total+?, study_minutes=study_minutes+? WHERE id=1""",
            (json.dumps(completed), payload.quiz_correct, payload.quiz_total, payload.study_minutes))
        row = conn.execute("SELECT * FROM progress WHERE id=1").fetchone()
    return {"completed_lessons": json.loads(row["completed_lessons"]), "quiz_correct": row["quiz_correct"],
            "quiz_total": row["quiz_total"], "study_minutes": row["study_minutes"]}

@app.get("/api/quiz/{lesson_id}")
def quiz(lesson_id: str):
    lesson_item = next((x for x in CONTENT["lessons"] if x["id"] == lesson_id), None)
    if not lesson_item:
        raise HTTPException(status_code=404, detail="Lesson not found")
    examples = lesson_item["examples"]
    questions = []
    for i, ex in enumerate(examples[:3]):
        distractors = [x["en"] for x in examples if x["en"] != ex["en"]]
        options = [ex["en"]] + distractors[:2]
        questions.append({"question": f"What does “{ex['fi']}” mean?", "answer": ex["en"], "options": options})
    return questions
