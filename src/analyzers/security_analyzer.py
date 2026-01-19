"""
Security Analyzer - analiza bezpieczeństwa logów serwerowych


"""

import re
from typing import List, Dict
from src.models import LogEntry, SecurityReport


class SecurityAnalyzer:
    def __init__(self, config: Dict):
        self.config = config

        # Kompilacja wyrażeń regularnych (optymalizacja)
        self.patterns = {
            'sql_injection': re.compile(config['patterns']['sql_injection']),
            'path_traversal': re.compile(config['patterns']['path_traversal']),
            'ip_address': re.compile(config['patterns']['ip_address'])
        }

    def analyze(self, entries: List[LogEntry]) -> SecurityReport:
        if not entries:
            print("[WARNING] Brak wpisów do analizy.")
            return SecurityReport()

        print("\n[INFO] Rozpoczynam analizę bezpieczeństwa...")

        report = SecurityReport()
        report.total_requests = len(entries)

        # Analiza każdego wpisu
        for entry in entries:
            self._detect_sql_injection(entry, report)
            self._detect_path_traversal(entry, report)
            self._detect_failed_auth(entry, report)
            self._track_brute_force(entry, report)

        print("[OK] Analiza bezpieczeństwa zakończona!")
        return report

    def _detect_sql_injection(self, entry: LogEntry, report: SecurityReport) -> None:
        if self.patterns['sql_injection'].search(entry.endpoint):
            report.sql_injection_attempts.append({
                'timestamp': entry.timestamp,
                'ip': entry.ip_address,
                'endpoint': entry.endpoint
            })
            report.add_suspicious_ip(entry.ip_address)

    def _detect_path_traversal(self, entry: LogEntry, report: SecurityReport) -> None:
        if self.patterns['path_traversal'].search(entry.endpoint):
            report.path_traversal_attempts.append({
                'timestamp': entry.timestamp,
                'ip': entry.ip_address,
                'endpoint': entry.endpoint
            })
            report.add_suspicious_ip(entry.ip_address)

    def _detect_failed_auth(self, entry: LogEntry, report: SecurityReport) -> None:
        if entry.status_code == 401:
            report.failed_auth_count += 1

    def _track_brute_force(self, entry: LogEntry, report: SecurityReport) -> None:
        if entry.status_code == 401 and '/login' in entry.endpoint:
            ip = entry.ip_address
            if ip not in report.brute_force_attempts:
                report.brute_force_attempts[ip] = 0
            report.brute_force_attempts[ip] += 1

            threshold = self.config['thresholds']['brute_force_attempts']
            if report.brute_force_attempts[ip] > threshold:
                report.add_suspicious_ip(ip)
