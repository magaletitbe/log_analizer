"""
Log Analyzer - Analizator Logów Serwerowych
Projekt na zaliczenie przedmiotu Programowanie w Pythonie

Wymagania:
1. Typy i struktury danych (list, dict, tuple, set)
2. Operacje I/O (input, print, pliki)
3. Dekompozycja problemu
4. Funkcje (programowanie strukturalne)
5. Klasy (programowanie obiektowe)
6. JSON (wczytywanie i zapis)
7. Wyrażenia regularne

"""

import json
from typing import Dict, List
from src.models import LogEntry, SecurityReport
from src.parsers import LogParser
from src.analyzers import SecurityAnalyzer
from src.statistics import StatisticsGenerator
from src.exporters import JSONExporter
from src.ui import display_menu, display_help, get_user_choice, ReportPrinter

def load_config(filepath: str) -> Dict:
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            config = json.load(file)
        print(f"[OK] Konfiguracja wczytana z {filepath}")
        return config
    except FileNotFoundError:
        print(f"[WARNING] Plik {filepath} nie istnieje, używam domyślnej konfiguracji")
        return get_default_config()
    except json.JSONDecodeError as e:
        print(f"[ERROR] Błąd parsowania JSON: {e}")
        return get_default_config()

def get_default_config() -> Dict:
    return {
        'patterns': {
            'sql_injection': r"('|\"|\bOR\b|\bAND\b|--|;|\/\*|\*\/|xp_|sp_|UNION|SELECT)",
            'path_traversal': r"\.\.[/\\]",
            'ip_address': r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
        },
        'thresholds': {
            'slow_request': 1.0,
            'brute_force_attempts': 3
        }
    }

def main() -> None:
    print(">> Uruchamiam Log Analyzer...")

    config = load_config('config.json')

    parser = LogParser()
    analyzer = SecurityAnalyzer(config)
    stats_generator = StatisticsGenerator(config)
    exporter = JSONExporter()
    printer = ReportPrinter(config)

    log_entries: List[LogEntry] | None = None
    security_report: SecurityReport = SecurityReport()
    statistics: Dict = {}

    while True:
        display_menu()
        choice = get_user_choice()

        if choice == '1':
            filepath = input("Podaj ścieżkę do pliku z logami (Enter = sample_logs.txt): ").strip()
            if not filepath:
                filepath = 'sample_logs.txt'

            log_entries = parser.parse_file(filepath)

            if log_entries:
                security_report = analyzer.analyze(log_entries)

                statistics = stats_generator.generate(log_entries)

        elif choice == '2':
            if not log_entries:
                print("[WARNING] Najpierw wczytaj plik z logami.")
                continue
            printer.print_report(statistics, security_report)

        elif choice == '3':
            if not statistics:
                print("[WARNING] Brak danych do eksportu. Wczytaj najpierw plik z logami.")
                continue

            filepath = input("Podaj nazwę pliku wyjściowego (Enter = results.json): ").strip()
            if not filepath:
                filepath = 'results.json'

            exporter.export(statistics, security_report, filepath)

        elif choice == '4':
            filepath = input("Podaj ścieżkę do pliku konfiguracyjnego (Enter = config.json): ").strip()
            if not filepath:
                filepath = 'config.json'

            config = load_config(filepath)

            analyzer = SecurityAnalyzer(config)
            stats_generator = StatisticsGenerator(config)
            printer = ReportPrinter(config)

            print("[OK] Konfiguracja przeładowana, komponenty zaktualizowane")

        elif choice == '5':
            display_help()

        elif choice == '0':
            print("\n>> Dziękuje za użycie Log Analyzer!")
            break

        else:
            print("[ERROR] Nieprawidłowy wybór. Spróbuj ponownie.")

if __name__ == "__main__":
    main()
