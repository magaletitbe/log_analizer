# Log Analyzer - Analizator Logów Serwerowych

## Opis Projektu

Log Analyzer to narzędzie do analizy logów serwerowych z elementami cybersecurity. Projekt demonstruje wszystkie kluczowe umiejętności programowania w Pythonie wymagane na zaliczenie przedmiotu.

Program wykrywa:
- Próby **SQL Injection** (OR, UNION, SELECT w URL)
- Próby **Path Traversal** (../ w ścieżkach)
- **Brute-force attacks** (wielokrotne nieudane logowania)
- **Wolne requesty** (response time > 1s)
- **Błędy HTTP** (statusy 4xx, 5xx)

## Zrealizowane Wymagania

### 1. Typy i struktury danych
- **Listy**: przechowywanie wpisów logów, wyników, podejrzanych IP
  ```python
  self.log_entries: List[LogEntry] = []
  self.suspicious_ips: List[str] = []
  ```
- **Słowniki**: parsowanie JSON, przechowywanie statystyk, counts
  ```python
  config: Dict = json.load(file)
  ip_dict: Dict[str, int] = defaultdict(int)
  ```
- **Krotki**: niemutowalne dane (IP + licznik requestów)
  ```python
  ip_counts: List[Tuple[str, int]] = sorted(ip_dict.items())
  ```
- **Set**: unikalne IP, deduplikacja
  ```python
  unique_ips = {entry.ip_address for entry in self.log_entries}
  ```

### 2. Operacje wejścia/wyjścia
- **input()**: interaktywne menu, pobieranie ścieżek plików
- **print()**: wyświetlanie wyników, statystyk, pomocy
- **open() + read**: wczytywanie logów z pliku tekstowego
- **open() + write**: zapis wyników do JSON

### 3. Dekompozycja problemu
Projekt podzielony na logiczne funkcje:
- `_detect_sql_injection()`: wykrywanie SQL Injection
- `_detect_path_traversal()`: wykrywanie Path Traversal
- `_detect_failed_auth()`: wykrywanie nieudanych autentykacji
- `_track_brute_force()`: śledzenie brute-force attacks

### 4. Programowanie strukturalne (funkcje)
Każda funkcja ma jedną odpowiedzialność (Single Responsibility Principle):
- `load_config()`: wczytuje tylko konfigurację
- `display_menu()`: wyświetla tylko menu
- `get_user_choice()`: pobiera tylko input od użytkownika
- `main()`: orkiestruje przepływ programu

### 5. Programowanie obiektowe (klasy)
Siedem głównych klas z enkapsulacją i Single Responsibility Principle:

**LogEntry** (`src/models/log_entry.py`)
- Reprezentuje pojedynczy wpis logu
- Metody: `is_error()`, `is_slow()`
- Atrybut instancji: timestamp, ip_address, method, etc.

**SecurityReport** (`src/models/security_report.py`)
- Przechowuje wyniki analizy bezpieczeństwa
- Metody: `add_suspicious_ip()`, `to_dict()`, `_calculate_threat_level()`
- Enkapsulacja danych: listy SQL injection attempts, brute-force counts

**LogParser** (`src/parsers/log_parser.py`)
- Odpowiada tylko za parsowanie plików
- Metody: `parse_file()`, `_parse_line()`
- Error handling: try-catch dla konwersji typów

**SecurityAnalyzer** (`src/analyzers/security_analyzer.py`)
- Odpowiada tylko za analizę bezpieczeństwa
- Metody: `analyze()`, `_detect_sql_injection()`, `_detect_path_traversal()`, etc.
- Kompozycja: używa LogEntry i SecurityReport

**StatisticsGenerator** (`src/statistics/stats_generator.py`)
- Odpowiada tylko za generowanie statystyk
- Metody: `generate()`
- Demonstracja: dict comprehension, sortowanie, set operations

**JSONExporter** (`src/exporters/json_exporter.py`)
- Odpowiada tylko za eksport do JSON
- Metody: `export()`
- Separation of Concerns: I/O oddzielone od logiki

**ReportPrinter** (`src/ui/report_printer.py`)
- Odpowiada tylko za wyświetlanie UI
- Metody: `print_report()`
- Separation of Concerns: prezentacja oddzielona od logiki biznesowej

### 6. Format JSON
**Wczytywanie**: `config.json` z regex patterns i thresholds
```python
with open('config.json', 'r') as file:
    config = json.load(file)
```

**Zapis**: `results.json` z wynikami analizy
```python
with open('results.json', 'w') as file:
    json.dump(results, file, indent=2)
```

### 7. Wyrażenia regularne (regex)
Wykorzystane do:
- **Parsowania logów**: timestamp, IP, HTTP method, endpoint, status
  ```python
  pattern = r'(\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2})\s+(\S+)\s+(\S+)...'
  ```
- **SQL Injection detection**: `OR`, `UNION`, `SELECT`, `--`, etc.
  ```python
  sql_pattern = r"('|\"|\bOR\b|\bAND\b|--|UNION|SELECT)"
  ```
- **Path Traversal detection**: `../` lub `..\`
  ```python
  path_pattern = r"\.\.[/\\]"
  ```

## Struktura Projektu

```
log-analyzer-projekt/
├── src/                           # Kod źródłowy (modułowa struktura)
│   ├── __init__.py
│   ├── models/                    # Modele danych
│   │   ├── __init__.py
│   │   ├── log_entry.py           # LogEntry class (~35 linii)
│   │   └── security_report.py     # SecurityReport class (~54 linie)
│   ├── parsers/                   # Parsowanie plików
│   │   ├── __init__.py
│   │   └── log_parser.py          # LogParser class (~50 linii)
│   ├── analyzers/                 # Analiza bezpieczeństwa
│   │   ├── __init__.py
│   │   └── security_analyzer.py   # SecurityAnalyzer class (~80 linii)
│   ├── statistics/                # Generowanie statystyk
│   │   ├── __init__.py
│   │   └── stats_generator.py     # StatisticsGenerator class (~50 linii)
│   ├── exporters/                 # Eksport danych
│   │   ├── __init__.py
│   │   └── json_exporter.py       # JSONExporter class (~30 linii)
│   └── ui/                        # Interfejs użytkownika
│       ├── __init__.py
│       ├── menu.py                # Menu functions (~50 linii)
│       └── report_printer.py      # ReportPrinter class (~50 linii)
├── main.py                        # Entry point - orchestration (~190 linii)
├── sample_logs.txt                # Przykładowe logi do analizy
├── config.json                    # Konfiguracja (regex patterns, thresholds)
├── results.json                   # Wyniki analizy (generowane automatycznie)
├── requirements.txt               # Wymagania (używa tylko stdlib!)
└── README.md                      # Ta dokumentacja
```

### Architektura Modułowa

Projekt zrefaktoryzowany zgodnie z **SOLID principles**:

**src/models/** - Modele danych
- `LogEntry`: Reprezentuje pojedynczy wpis logu
- `SecurityReport`: Enkapsuluje wyniki analizy bezpieczeństwa

**src/parsers/** - Parsowanie
- `LogParser`: Odpowiada tylko za parsowanie plików logów (+ error handling)

**src/analyzers/** - Analiza
- `SecurityAnalyzer`: Wykrywa zagrożenia (SQL injection, path traversal, brute-force)

**src/statistics/** - Statystyki
- `StatisticsGenerator`: Generuje statystyki z przeanalizowanych logów

**src/exporters/** - Eksport
- `JSONExporter`: Eksportuje wyniki do JSON

**src/ui/** - Interfejs użytkownika
- `menu.py`: Menu interaktywne, input użytkownika
- `ReportPrinter`: Wyświetlanie raportów w konsoli

**main.py** - Orkiestrator
- Komponuje wszystkie moduły razem (Dependency Injection)
- Zarządza przepływem programu
- Jeden plik, jedna odpowiedzialność: coordination

## Jak Uruchomić

### Wymagania
- Python 3.10+ (zalecane: Python 3.12+)
- Żadne zewnętrzne pakiety! Tylko standardowa biblioteka

### Instalacja i uruchomienie
```bash
# 1. Przejdź do katalogu projektu
cd "D:\Projekty Smithy\ClaudeDesktop\log-analyzer-projekt"

# 2. Uruchom program
python main.py

# 3. Wybierz opcję z menu
#    - 1: Wczytaj i analizuj logi (użyj sample_logs.txt)
#    - 2: Wyświetl podsumowanie
#    - 3: Eksportuj do JSON (tworzy results.json)
#    - 4: Wczytaj nową konfigurację
#    - 5: Pomoc
#    - 0: Wyjście
```

### Przykładowe użycie
```
LOG ANALYZER - Analizator Logów Serwerowych
==============================================================
Wybierz opcję:
  1. Wczytaj i analizuj plik z logami
  2. Wyświetl podsumowanie analizy
  3. Eksportuj wyniki do JSON
  4. Wczytaj nową konfigurację
  5. Pomoc
  0. Wyjście

Twój wybór: 1
Podaj ścieżkę do pliku z logami (Enter = sample_logs.txt): [ENTER]
Wczytano 15 wpisów z sample_logs.txt
Rozpoczynam analizę logów...
Analiza zakończona!

Twój wybór: 2
PODSUMOWANIE ANALIZY LOGÓW
==============================================================
Statystyki ogólne:
   • Całkowita liczba requestów: 15
   • Unikalne IP: 6
   • Wskaźnik błędów: 33.33%

Analiza bezpieczeństwa:
   • Poziom zagrożenia: HIGH
   • Próby SQL Injection: 1
   • Próby Path Traversal: 1
   • Podejrzane IP: 1

Podejrzane adresy IP:
   • 10.0.0.50
```

## Format Logów

Program oczekuje logów w formacie:
```
YYYY-MM-DD HH:MM:SS IP METHOD ENDPOINT STATUS RESPONSE_TIME
```

Przykład:
```
2025-11-03 10:15:23 192.168.1.100 GET /api/users 200 0.045
2025-11-03 10:15:45 192.168.1.100 POST /api/login 401 0.023
```

## Konfiguracja

Edytuj `config.json` aby dostosować:
- **Regex patterns**: SQL injection, path traversal
- **Thresholds**: Czas wolnych requestów, liczba prób brute-force


Projekt stworzony na zaliczenie przedmiotu **Programowanie w Pythonie**

