"""
Statistics Generator - generowanie statystyk z logów


"""

from typing import List, Dict, Tuple, Any
from collections import defaultdict
from src.models import LogEntry


class StatisticsGenerator:

    def __init__(self, config: Dict):
        self.config = config

    def generate(self, entries: List[LogEntry]) -> Dict[str, Any]:
        if not entries:
            return {}

        ip_dict: Dict[str, int] = defaultdict(int)

        for entry in entries:
            ip_dict[entry.ip_address] += 1

        ip_counts = sorted(ip_dict.items(), key=lambda x: x[1], reverse=True)

        unique_ips = {entry.ip_address for entry in entries}

        status_codes = defaultdict(int)
        for entry in entries:
            status_codes[entry.status_code] += 1

        slow_requests = [
            {
                'timestamp': entry.timestamp,
                'endpoint': entry.endpoint,
                'response_time': entry.response_time
            }
            for entry in entries
            if entry.is_slow(self.config['thresholds']['slow_request'])
        ]

        return {
            'total_requests': len(entries),
            'unique_ips': len(unique_ips),
            'top_ips': ip_counts[:5],  # Top 5 IP
            'status_codes': dict(status_codes),
            'slow_requests': slow_requests,
            'error_rate': sum(1 for e in entries if e.is_error()) / len(entries)
        }
