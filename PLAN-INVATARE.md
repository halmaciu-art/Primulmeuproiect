# Plan de învățare: 5 zile

Ritm recomandat: aproximativ 60–90 de minute pe zi. Lucrează în pași mici: cere Copilotului să explice, încearcă singur, apoi cere o verificare.

## Ziua 1 — Proiectul și uneltele

- Instalează Python 3.10+, Node.js LTS și Git dacă lipsesc.
- Pornește backend-ul și frontend-ul urmând README-ul.
- Deschide `http://localhost:8000/docs` și interfața React.
- Urmărește structura folderelor și identifică unde sunt UI-ul, API-ul și SQL-ul.
- Demo: schimbă titlul aplicației și textul principal din interfață.

Prompt Copilot: „Explică-mi, pe rând, ce se întâmplă când pornesc frontend-ul și backend-ul. Nu modifica fișierele.”

## Ziua 2 — React și TypeScript

- Învață componentele, `useState`, evenimentele și formularele.
- Modifică formularul de sarcini: adaugă un mesaj când lista este goală.
- Adaugă un filtru vizual: toate / active / finalizate.
- Demo: interfață de listă de sarcini care funcționează cu date locale.

Prompt Copilot: „Ajută-mă să adaug filtrul. Împarte lucrul în pași mici și explică ce fișiere atingem înainte să le modifici.”

## Ziua 3 — API cu FastAPI

- Învață ce sunt endpoint-urile, metodele HTTP și codurile de răspuns.
- Testează `GET /api/health` și endpoint-urile pentru sarcini în `/docs`.
- Adaugă un câmp simplu la răspunsul de health și verifică-l în browser.
- Demo: API care răspunde la cereri și validează datele primite.

Prompt Copilot: „Explică-mi traseul unei cereri POST de la formular până la endpoint. Arată-mi și cum testez răspunsul.”

## Ziua 4 — SQL și persistența

- Citește `database/schema.sql`: tabel, cheie primară și constrângeri.
- Exersează `SELECT`, `INSERT`, `UPDATE` și `DELETE` cu sarcinile.
- Schimbă validarea titlului și verifică ce se întâmplă pentru un titlu gol.
- Demo: sarcinile rămân salvate după repornirea API-ului.

Prompt Copilot: „Explică această interogare SQL și de ce valorile utilizatorului trebuie trimise ca parametri, nu concatenate în șir.”

## Ziua 5 — Demo full-stack și verificare

- Adaugă o funcționalitate mică aleasă de tine, de exemplu un termen-limită sau un contor de sarcini active.
- Testează cazul normal, câmpurile goale și oprirea temporară a API-ului.
- Cere Copilotului să revizuiască strict fișierele schimbate și să explice orice problemă găsită.
- Demo: prezintă fluxul complet — React → FastAPI → SQL → React.

Prompt Copilot: „Vreau să adaug [funcționalitatea]. Propune întâi pașii și fișierele afectate. După ce confirm, implementează minimul necesar și explică cum testez manual.”

## Obiceiuri bune când folosești Copilot

1. Cere explicații înainte să ceri implementarea.
2. Dă context: ce vrei să obții, ce fișiere sunt implicate și ce nu trebuie schimbat.
3. Cere o singură funcționalitate mică odată.
4. Citește diff-ul și rulează aplicația după fiecare schimbare.
5. Nu lipi parole sau chei API în prompturi ori în repository.
