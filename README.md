# Primulmeuproiect

Proiect de învățare full-stack: frontend React + TypeScript, backend Python + FastAPI și bază de date SQLite interogată cu SQL.

## Structură

```text
backend/                 API-ul Python
  app/main.py            endpoint-uri și conectarea aplicației
  requirements.txt       dependențe Python
database/schema.sql      schema bazei de date
frontend/                aplicația React + TypeScript + Vite
  src/                   componente și stiluri
demo.py                  demo Python din terminal
PLAN-INVATARE.md         plan de studiu pe 5 zile și exerciții Copilot
```

## Pornire locală (Windows PowerShell)

Ai nevoie de Python 3.10+ și Node.js LTS instalate.

1. Creează și activează mediul Python, apoi instalează backend-ul:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r backend/requirements.txt
   ```

2. Pornește API-ul din folderul proiectului:

   ```powershell
   python -m uvicorn app.main:app --reload --app-dir backend
   ```

   API-ul este la `http://localhost:8000`; documentația interactivă este la `http://localhost:8000/docs`.

3. Într-un al doilea terminal, instalează și pornește frontend-ul:

   ```powershell
   npm --prefix frontend install
   npm --prefix frontend run dev
   ```

   Deschide adresa afișată de Vite (implicit `http://localhost:5173`). Baza SQLite se creează automat la prima pornire în `backend/data/tasks.db`.

## Demo-ul inclus

Aplicația afișează sarcini din baza de date și permite adăugarea, bifarea și ștergerea lor. Schema SQL se află în `database/schema.sql`.

Pentru demo-ul Python independent din terminal:

```powershell
python demo.py
```

Vezi [planul de învățare](PLAN-INVATARE.md) pentru pașii următori și exemple de prompturi pentru Copilot.
