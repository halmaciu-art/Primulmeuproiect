---
applyTo: "database/**"
---

# Instrucțiuni pentru SQL și baza de date

- Păstrează schema compatibilă cu SQLite și fă scripturile de inițializare idempotente.
- Definește constrângeri SQL pentru regulile importante ale datelor, nu doar în interfață.
- Dacă schimbi schema, actualizează și codul backend care citește sau scrie în tabele.
- Folosește interogări parametrizate în codul aplicației; nu construi SQL prin concatenarea datelor.
- Nu adăuga date personale sau secrete în schema ori fișierele SQL.
