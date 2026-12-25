# Evidencija knjiga (CRUD veb aplikacija)

Jednostavna veb aplikacija za vođenje evidencije knjiga napravljena u Python-u (Flask) sa SQLite bazom podataka i postavljena na Render oblak.

## Linkovi
- **Aplikacija uživo:** https://crud-projekat.onrender.com
- **Izvorni kod:** https://github.com


## Funkcionalnosti (CRUD)
- **Create (Dodavanje):** unos nove knjige i autora preko forme (`/dodaj`).
- **Read (Prikaz):** pregled svih sačuvanih knjiga u tabeli (`/`).
- **Update (Izmena):** direktna izmena naziva knjige u redu tabele (`/izmeni/<id>`).
- **Delete (Brisanje):** uklanjanje knjige iz baze (`/obrisi/<id>`).

## Korišćene tehnologije
- Python i Flask (`app.py`)
- SQLite baza podataka (`baza.db`)
- HTML i CSS (`templates/index.html`)
- Gunicorn i Render za postavljanje na oblak (`requirements.txt`)
