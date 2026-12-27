# \# Workout Tracker (PythonEindevaluatie)

# 

# Een consoleapplicatie in Python om trainingen, oefeningen en voortgang bij te houden met opslag in SQLite.

# 

# \## Projectstructuur

# 

# \- `main.py` — startpunt van de applicatie.

# \- `config.example.json` — voorbeeld van het configuratiebestand (kopieer dit naar `config.json`).

# \- `tracker/config.py` — inlezen van instellingen uit `config.json`.

# \- `tracker/models.py` — klassen `Workout` en `Exercise`.

# \- `tracker/db.py` — SQLite-database (tabellen aanmaken, CRUD-bewerkingen, zoeken).

# \- `tracker/reports.py` — statistieken berekenen en rapporten exporteren naar CSV.

# \- `tracker/cli.py` — tekstmenu voor interactie met de gebruiker.

# 

# \## Installatie en uitvoeren

# 

# 1\. Kloon de repository of open deze in Spyder.

# 2\. Kopieer `config.example.json` en hernoem de kopie naar `config.json`:

# &#x20;  ```json

# &#x20;  {

# &#x20;    "database\_path": "data/fitness.db",

# &#x20;    "reports\_dir": "reports"

# &#x20;  }

