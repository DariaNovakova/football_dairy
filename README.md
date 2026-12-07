# Football Diary (`football_dairy`)

Osobní dlouhodobý fotbalový deník a analytická platforma pro Sebastiana.

## Spuštění (Docker)
```bash
make up        # Postgres + web, migrace a baseline data se nahrají samy
open http://localhost:8000
make down
```

## Účty (rodič a hráč)
```bash
docker compose exec web python manage.py create_account rodic --role parent
docker compose exec web python manage.py create_account sebastian --role player
```
Heslo se zadá interaktivně. Bez Dockeru stejně přes `python manage.py create_account …`.

## Spuštění bez Dockeru
```bash
python -m venv venv && . venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env   # údaje k lokálnímu Postgresu
make migrate seed run
```

## Kontroly
`make guard` = kontrola duplicit, jedné pravdy, délky souborů a testy.

## Dokumentace
- Architektura: [ARCH.md](ARCH.md)
- Datový model: [docs/DATOVY_MODEL.md](docs/DATOVY_MODEL.md)
- UX a moduly: [docs/UX_A_MODULY.md](docs/UX_A_MODULY.md)
- Plán stavby: [PLAN.md](PLAN.md)
- Rozhodnutí: [ROZHODNUTI.md](ROZHODNUTI.md)
