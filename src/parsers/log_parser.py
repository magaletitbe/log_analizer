"""
Log Parser - parsowanie plików z logami serwerowymi


"""

import re
from typing import List, Optional
from src.models import LogEntry


class LogParser:
    def parse_file(self, filepath: str) -> List[LogEntry]:
        log_entries = []

        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                for line_number, line in enumerate(file, start=1):
                    line = line.strip()
                    if not line:
                        continue

                    log_entry = self._parse_line(line)
                    if log_entry:
                        log_entries.append(log_entry)
                    else:
                        print(f"[WARNING] Nie udało sie sparsować linii {line_number}: {line[:50]}...")

            print(f"[OK] Wczytano {len(log_entries)} wpisów z {filepath}")

        except FileNotFoundError:
            print(f"[ERROR] Błąd: Plik {filepath} nie istnieje!")
        except Exception as e:
            print(f"[ERROR] Błąd podczas wczytywania pliku: {e}")

        return log_entries

    def _parse_line(self, line: str) -> Optional[LogEntry]:
        pattern = r'(\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2})\s+(\S+)\s+(\S+)\s+(.+?)\s+(\d{3})\s+([\d.]+)$'
        match = re.match(pattern, line)

        if not match:
            return None

        timestamp, ip, method, endpoint, status, response_time = match.groups()

        try:
            return LogEntry(
                timestamp=timestamp,
                ip_address=ip,
                method=method,
                endpoint=endpoint,
                status_code=int(status),
                response_time=float(response_time)
            )
        except ValueError as e:
            print(f"[WARNING] Błąd konwersji danych: {e} (linia: {line[:50]}...)")
            return None
