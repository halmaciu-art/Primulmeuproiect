# Instrucțiuni Copilot pentru repository

## Contextul proiectului

- Frontend: React, TypeScript și Vite în `frontend/`.
- Backend: FastAPI și Python în `backend/`.
- Baza de date: SQLite; schema SQL este în `database/schema.sql`.
- Demo-ul full-stack este o listă de sarcini: interfață → API → bază de date.

## Cum să lucrezi

- Răspunde și explică pașii în limba română.
- Păstrează modificările mici și în concordanță cu structura existentă.
- Pentru o funcționalitate full-stack, urmărește întregul flux: UI → endpoint API → SQL → răspuns UI.
- Menționează fișierele pe care intenționezi să le schimbi și motivul, apoi explică pe scurt schimbarea.
- Nu adăuga dependențe, servicii sau abstracții fără un motiv clar.
- Nu introduce parole, tokenuri sau alte secrete în cod ori în repository.

## Verificare

- Frontend: `npm --prefix frontend run check` și `npm --prefix frontend run build`.
- Backend: pornește cu `python -m uvicorn app.main:app --reload --app-dir backend` și verifică API-ul la `/docs`.
- Dacă uneltele necesare nu sunt instalate, spune clar ce verificări nu au putut fi rulate.

Instrucțiunile detaliate, aplicate în funcție de fișier, sunt în `.github/instructions/`.
