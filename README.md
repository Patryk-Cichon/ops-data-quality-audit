# Ops Data Quality Audit

Projekt zaliczeniowy: lokalny audyt jakości danych na zbiorze **Steam Games Dataset** (`data/games.csv`, ok. 120k rekordów) z wykorzystaniem Pythona (`pandas`, `sqlite3`, `re`) oraz lokalnej bazy SQLite (`data/audit.db`)

## Po co ten projekt (w skrócie)
Zamiast ręcznie klikać po plikach CSV, skrypt sprawdza wybrane reguły jakości danych i zapisuje wykryte problemy do tabeli `data_quality_issues` (`id`, `app_id`, `rule_code`, `severity`, `column_name`, `details`), żeby później łatwo zrobić podsumowanie i załączyć dowody do raportu PDF.

## Struktura repozytorium
- `src/rules.py` — reguły walidacji zwracające krotki problemów (`check_negative_prices`, `check_duplicates`, `HTML_reviews`).
- `src/db_logger.py` — połączenie z SQLite, tworzenie tabeli `data_quality_issues` oraz logowanie wybranych anomalii (`log_missing_names`, `log_reviews_without_playtime`).
- `src/data_check.py` — dodatkowy skrypt kontrolny/sprawdzający.
- `src/audit_summary.py` — szybkie podsumowanie zawartości `data/audit.db` (liczba rekordów, rozbicie po `rule_code`, przykłady).
- `src/_archive/` — wcześniejsze skrypty eksploracyjne i testowe (zachowane dla historii, wyłączone z głównego widoku).
- `data/` — lokalne pliki robocze (`games.csv` — nie wrzucać na GitHuba; `audit.db` — baza wynikowa).
- `sql/` — miejsce na zapytania/schematy SQL.
- `outputs/` — eksporty / materiały pomocnicze pod raport.

## Jak to uruchomić lokalnie
1. Upewnij się, że `data/games.csv` znajduje się w folderze `data/`.
2. Uruchom wybrane moduły z `src/` w PyCharmie lub z katalogu głównego repozytorium
3. Podejrzyj tabelę `data_quality_issues` w lokalnym `data/audit.db` (np. przez wtyczkę SQLite w IDE) i odpal podsumowanie:
   ```bash
   python src/audit_summary.py