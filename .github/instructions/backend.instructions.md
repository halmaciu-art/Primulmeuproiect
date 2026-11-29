---
applyTo: "backend/**"
---

# Instrucțiuni pentru backend

- Folosește Python și FastAPI; păstrează endpoint-urile și modelele în stilul proiectului existent.
- Validează datele de intrare cu modele Pydantic și returnează erori HTTP explicite.
- Pentru SQLite, folosește interogări parametrizate; nu concatena datele utilizatorului în SQL.
- Închide conexiunile la baza de date și confirmă explicit operațiile de scriere.
- La modificări de API, păstrează frontend-ul și documentația OpenAPI compatibile.
- Nu ascunde excepțiile și nu returna răspunsuri de succes pentru operații eșuate.

## Verificare

- Instalează dependențele cu `python -m pip install -r backend/requirements.txt`.
- Pornește API-ul din rădăcina repository-ului cu `python -m uvicorn app.main:app --reload --app-dir backend`.
