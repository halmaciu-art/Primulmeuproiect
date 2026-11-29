import { type FormEvent, useEffect, useState } from "react";

interface Task {
  id: number;
  title: string;
  is_done: boolean;
  created_at: string;
}

const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

async function readError(response: Response): Promise<string> {
  try {
    const body: { detail?: string } = await response.json();
    return body.detail ?? `Cererea a eșuat (${response.status}).`;
  } catch {
    return `Cererea a eșuat (${response.status}).`;
  }
}

function App() {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [title, setTitle] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadTasks() {
      try {
        const response = await fetch(`${API_URL}/api/tasks`);
        if (!response.ok) {
          throw new Error(await readError(response));
        }
        setTasks((await response.json()) as Task[]);
      } catch (loadError) {
        setError(
          loadError instanceof Error
            ? loadError.message
            : "Nu s-au putut încărca sarcinile.",
        );
      } finally {
        setLoading(false);
      }
    }

    void loadTasks();
  }, []);

  async function addTask(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");

    try {
      const response = await fetch(`${API_URL}/api/tasks`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title }),
      });
      if (!response.ok) {
        throw new Error(await readError(response));
      }
      const task = (await response.json()) as Task;
      setTasks((currentTasks) => [task, ...currentTasks]);
      setTitle("");
    } catch (saveError) {
      setError(
        saveError instanceof Error
          ? saveError.message
          : "Nu s-a putut salva sarcina.",
      );
    }
  }

  async function updateTask(task: Task) {
    setError("");

    try {
      const response = await fetch(`${API_URL}/api/tasks/${task.id}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ is_done: !task.is_done }),
      });
      if (!response.ok) {
        throw new Error(await readError(response));
      }
      const updatedTask = (await response.json()) as Task;
      setTasks((currentTasks) =>
        currentTasks.map((item) =>
          item.id === updatedTask.id ? updatedTask : item,
        ),
      );
    } catch (updateError) {
      setError(
        updateError instanceof Error
          ? updateError.message
          : "Nu s-a putut actualiza sarcina.",
      );
    }
  }

  async function removeTask(taskId: number) {
    setError("");

    try {
      const response = await fetch(`${API_URL}/api/tasks/${taskId}`, {
        method: "DELETE",
      });
      if (!response.ok) {
        throw new Error(await readError(response));
      }
      setTasks((currentTasks) =>
        currentTasks.filter((task) => task.id !== taskId),
      );
    } catch (deleteError) {
      setError(
        deleteError instanceof Error
          ? deleteError.message
          : "Nu s-a putut șterge sarcina.",
      );
    }
  }

  const completedCount = tasks.filter((task) => task.is_done).length;

  return (
    <main className="page">
      <section className="task-card" aria-labelledby="page-title">
        <p className="eyebrow">Demo full-stack</p>
        <h1 id="page-title">Lista mea de sarcini</h1>
        <p className="intro">
          React vorbește cu API-ul Python, iar sarcinile sunt salvate în SQLite.
        </p>

        <form className="task-form" onSubmit={addTask}>
          <label className="visually-hidden" htmlFor="task-title">
            Sarcină nouă
          </label>
          <input
            id="task-title"
            maxLength={120}
            onChange={(event) => setTitle(event.target.value)}
            placeholder="Ce vrei să faci?"
            required
            value={title}
          />
          <button type="submit">Adaugă</button>
        </form>

        {error && (
          <p className="message error" role="alert">
            {error}
          </p>
        )}

        <div className="list-heading">
          <h2>Sarcini</h2>
          <span>
            {completedCount} din {tasks.length} finalizate
          </span>
        </div>

        {loading ? (
          <p className="message">Se încarcă sarcinile...</p>
        ) : tasks.length === 0 ? (
          <p className="empty-state">Lista este goală. Adaugă prima sarcină!</p>
        ) : (
          <ul className="task-list">
            {tasks.map((task) => (
              <li className="task-item" key={task.id}>
                <label className={task.is_done ? "task done" : "task"}>
                  <input
                    checked={task.is_done}
                    onChange={() => void updateTask(task)}
                    type="checkbox"
                  />
                  <span>{task.title}</span>
                </label>
                <button
                  aria-label={`Șterge: ${task.title}`}
                  className="delete-button"
                  onClick={() => void removeTask(task.id)}
                  type="button"
                >
                  Șterge
                </button>
              </li>
            ))}
          </ul>
        )}
      </section>
    </main>
  );
}

export default App;
