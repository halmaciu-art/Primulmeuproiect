import sqlite3
from contextlib import asynccontextmanager, closing
from pathlib import Path
from typing import Annotated

from fastapi import FastAPI, HTTPException, Response, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATABASE_PATH = PROJECT_ROOT / "backend" / "data" / "tasks.db"
SCHEMA_PATH = PROJECT_ROOT / "database" / "schema.sql"


def initialize_database() -> None:
    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        connection.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        connection.commit()


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialize_database()
    yield


app = FastAPI(title="Primulmeuproiect API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TaskCreate(BaseModel):
    title: Annotated[str, Field(min_length=1, max_length=120)]

    @field_validator("title")
    @classmethod
    def title_must_not_be_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Titlul nu poate fi gol.")
        return value.strip()


class TaskUpdate(BaseModel):
    is_done: bool


class Task(BaseModel):
    id: int
    title: str
    is_done: bool
    created_at: str


def task_from_row(row: sqlite3.Row) -> Task:
    return Task(
        id=row["id"],
        title=row["title"],
        is_done=bool(row["is_done"]),
        created_at=row["created_at"],
    )


@app.get("/api/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/tasks", response_model=list[Task])
def list_tasks() -> list[Task]:
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute(
            "SELECT id, title, is_done, created_at FROM tasks ORDER BY id DESC"
        ).fetchall()
    return [task_from_row(row) for row in rows]


@app.post("/api/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate) -> Task:
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        connection.row_factory = sqlite3.Row
        cursor = connection.execute(
            "INSERT INTO tasks (title) VALUES (?)",
            (task.title,),
        )
        connection.commit()
        row = connection.execute(
            "SELECT id, title, is_done, created_at FROM tasks WHERE id = ?",
            (cursor.lastrowid,),
        ).fetchone()
    return task_from_row(row)


@app.patch("/api/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, update: TaskUpdate) -> Task:
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        connection.row_factory = sqlite3.Row
        cursor = connection.execute(
            "UPDATE tasks SET is_done = ? WHERE id = ?",
            (int(update.is_done), task_id),
        )
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Sarcina nu a fost găsită.")
        connection.commit()
        row = connection.execute(
            "SELECT id, title, is_done, created_at FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()
    return task_from_row(row)


@app.delete("/api/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int) -> Response:
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        cursor = connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Sarcina nu a fost găsită.")
        connection.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
