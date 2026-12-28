# Notatki do sprawozdania - ABD

## Wymagania prowadzącego
- Terminy (ISOD): Spr0 - 20.12.2026 20:00; ostateczny - 14.01.2027
- Forma oddania: plik w polu "Sprawozdanie" na ISOD
- Zawartość: schemat bazy, schemat obiektów i połączeń, lista zrealizowanych operacji, zrzuty ekranu
- Sekcje: 1. Zakres funkcjonalny, 2. Architektura techniczna, 3. Schemat bazy i obiektów,
  4. Realizacja (zrzuty + co widać w bazie), 5. Dalsze możliwości rozwoju i wnioski
- Min. 5 tabel (bez tabel użytkowników), baza SQL, klient-serwer, web: REST API lub HTML API
- Zakres skrócony po uwagach prowadzącego - brak potwierdzenia

---

## Krok 0 - Środowisko
**Co zrobiłem:**
- repo, struktura katalogów, venv, PostgreSQL 17 w Dockerze, FastAPI + `health`

**Decyzje i dlaczego:**
- PostgreSQL w Dockerze: identyczne środowisko u każdego, łatwy reset bazy (`docker compose down -v`)
- bcrypt bezpośrednio zamiast passlib: passlib nie jest rozwijany
- pyJWT zamiast python-jose: polecany w dokumentacji FastAPI
- konfiguracja w `.env` (pydantic-settings): hasła poza repozytorium

**Problemy:**
-

---

## Krok 1 - Model bazy danych
**Co zrobiłem:**
**Do zrobienia:**
- modele SQLAlchemy dla tabel, alembic i pierwsza migracja
**Decyzje i dlaczego:**
**Problemy:**