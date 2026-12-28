# Katalog danych z kontrolą jakości danych

Projekt na przedmiot *Metody tworzenia aplikacji bazodanowych*
Stack: FastAPI, SQLAlchemy 2, PostgreSQL 17, Alembic

## Uruchomienie

1. `cp .env.example .env` i uzupełnij `SECRET_KEY`
2. `docker compose up -d`
3. `python -m venv .venv` i aktywacja środowiska
4. `pip install -r requirements.txt`
5. `uvicorn app.main:app --reload`
6. http://127.0.0.1:8000/docs

(Migracje i seed - do dopisania w kroku 1.)