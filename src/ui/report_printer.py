"""
Report Printer - wyświetlanie raportów w konsoli


"""

from typing import Dict, Any
from src.models import SecurityReport


class ReportPrinter:

    def __init__(self, config: Dict):
        self.config = config

    def print_report(self, stats: Dict[str, Any], report: SecurityReport) -> None:
        if not stats:
            print(">> Brak danych do wyswietlenia. Wczytaj najpierw plik z logami.")
            return

        print("\n" + "="*70)
        print("PODSUMOWANIE ANALIZY LOGOW")
        print("="*70)

        print(f"\nStatystyki ogolne:")
        print(f"   - Calkowita liczba requestow: {stats['total_requests']}")
        print(f"   - Unikalne IP: {stats['unique_ips']}")
        print(f"   - Wskaznik bledow: {stats['error_rate']:.2%}")

        print(f"\nTop 5 najbardziej aktywnych IP:")
        for ip, count in stats['top_ips']:
            print(f"   - {ip}: {count} requestow")

        print(f"\nAnaliza bezpieczenstwa:")
        print(f"   - Poziom zagrozenia: {report.to_dict()['threat_level']}")
        print(f"   - Proby SQL Injection: {len(report.sql_injection_attempts)}")
        print(f"   - Proby Path Traversal: {len(report.path_traversal_attempts)}")
        print(f"   - Nieudane autentykacje: {report.failed_auth_count}")
        print(f"   - Podejrzane IP: {len(report.suspicious_ips)}")

        if report.suspicious_ips:
            print(f"\n!! Podejrzane adresy IP:")
            for ip in report.suspicious_ips:
                print(f"   - {ip}")

        if stats['slow_requests']:
            print(f"\nWolne requesty (>{self.config['thresholds']['slow_request']}s):")
            for req in stats['slow_requests'][:3]:  # Top 3 najwolniejsze
                print(f"   - {req['endpoint']}: {req['response_time']}s")

        print("\n" + "="*70)
