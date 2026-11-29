---
applyTo: "frontend/**"
---

# Instrucțiuni pentru frontend

- Folosește React cu componente funcționale și TypeScript strict.
- Păstrează componentele accesibile: etichete pentru inputuri, butoane cu nume clare și mesaje de eroare anunțate.
- Gestionează explicit stările de încărcare, succes și eroare pentru cererile API.
- Folosește `VITE_API_URL` pentru adresa API și păstrează funcțională valoarea implicită locală.
- Păstrează stilurile în `src/style.css`, dacă nu există un motiv clar pentru altă structură.
- Interfața și textele vizibile utilizatorului trebuie să fie în limba română.

## Verificare

- `npm --prefix frontend run check`
- `npm --prefix frontend run build`
