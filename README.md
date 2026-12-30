# Workout Tracker (Python Eindevaluatie)

Een command-line applicatie in Python om trainingen, oefeningen en voortgang bij te houden met opslag in SQLite.

## Projectstructuur

- `main.py` — startpunt van de applicatie.
- `config.example.json` — voorbeeld van het configuratiebestand (kopieer dit naar `config.json`).
- `tracker/config.py` — inlezen van instellingen uit `config.json`.
- `tracker/models.py` — domeinklassen (`Workout` en `Exercise`).
- `tracker/db.py` — SQLite-database (tabellen aanmaken, CRUD-bewerkingen, zoeken).
- `tracker/reports.py` — statistieken berekenen en rapporten exporteren naar CSV.
- `tracker/cli.py` — tekstmenu voor interactie met de gebruiker.

## Functionaliteiten

- SQLite-database met meerdere tabellen (trainingen en oefeningen).
- Opzoeken, toevoegen en aanpassen van gegevens via de terminal.
- Exporteren van statistieken/rapporten naar CSV.

## Installatie en uitvoeren

1. Kloon de repository:
   bash
   git clone <URL_VAN_JE_REPO>
   cd <MAP_NAAM>
