"""
Menu - interfejs użytkownika (menu interaktywne)


"""


def display_menu() -> None:
    print("\n" + "="*70)
    print("LOG ANALYZER - Analizator Logow Serwerowych")
    print("="*70)
    print("\nWybierz opcję:")
    print("  1. Wczytaj i analizuj plik z logami")
    print("  2. Wyświetl podsumowanie analizy")
    print("  3. Eksportuj wyniki do JSON")
    print("  4. Wczytaj nową konfigurację")
    print("  5. Pomoc")
    print("  0. Wyjście")
    print("-"*70)


def display_help() -> None:
    help_text = """
    POMOC - Log Analyzer

    Program analizuje logi serwerowe i wykrywa potencjalne zagrozenia:

    Co wykrywa:
       - Proby SQL Injection (OR, UNION, SELECT w URL)
       - Proby Path Traversal (../ w URL)
       - Brute-force attacks (wielokrotne nieudane logowania)
       - Wolne requesty (response time > 1s)
       - Bledy HTTP (status 4xx, 5xx)

    Format logu:
       YYYY-MM-DD HH:MM:SS IP METHOD ENDPOINT STATUS RESPONSE_TIME

       Przyklad:
       2025-11-03 10:15:23 192.168.1.100 GET /api/users 200 0.045

    Pliki:
       - sample_logs.txt - przykladowe logi
       - config.json - konfiguracja (regex patterns, thresholds)
       - results.json - wyniki analizy (generowane przez opcje 3)

    Jak uzywac:
       1. Najpierw wczytaj logi (opcja 1)
       2. Wyswietl podsumowanie (opcja 2)
       3. Eksportuj do JSON (opcja 3)
    """
    print(help_text)


def get_user_choice() -> str:
    choice = input("\nTwój wybór: ").strip()
    return choice
