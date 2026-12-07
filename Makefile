PY ?= python
COMPOSE ?= docker compose

.PHONY: up down logs seed migrate run test guard guard-dup guard-shared guard-len

## Docker (doporučeno)
up:            ## spustí databázi i web na http://localhost:8000
	$(COMPOSE) up -d --build
down:
	$(COMPOSE) down
logs:
	$(COMPOSE) logs -f web

## Lokálně bez Dockeru (vyžaduje Postgres podle .env)
migrate:
	$(PY) manage.py migrate
seed:
	$(PY) manage.py seed_baseline
run:
	$(PY) manage.py runserver 8000

## Testy a strážci
test:
	$(PY) -m pytest -q
guard-dup:
	$(PY) -m pylint --disable=all --enable=duplicate-code --min-similarity-lines=8 --ignore=migrations \
		config shared core metrics analytics web
guard-shared:
	$(PY) scripts/check_shared.py
guard-len:
	$(PY) scripts/check_length.py
guard: guard-dup guard-shared guard-len test
