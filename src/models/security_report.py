"""
Security Report - raport z analizy bezpieczeństwa


"""

from typing import List, Dict


class SecurityReport:

    def __init__(self):
        self.suspicious_ips: List[str] = []
        self.sql_injection_attempts: List[Dict] = []
        self.path_traversal_attempts: List[Dict] = []
        self.brute_force_attempts: Dict[str, int] = {}
        self.failed_auth_count: int = 0
        self.total_requests: int = 0

    def add_suspicious_ip(self, ip: str) -> None:
        if ip not in self.suspicious_ips:
            self.suspicious_ips.append(ip)

    def to_dict(self) -> Dict:
        return {
            "suspicious_ips": self.suspicious_ips,
            "sql_injection_attempts": self.sql_injection_attempts,
            "path_traversal_attempts": self.path_traversal_attempts,
            "brute_force_attempts": self.brute_force_attempts,
            "failed_auth_count": self.failed_auth_count,
            "total_requests": self.total_requests,
            "threat_level": self._calculate_threat_level()
        }

    def _calculate_threat_level(self) -> str:
        threat_score = 0
        threat_score += len(self.sql_injection_attempts) * 3
        threat_score += len(self.path_traversal_attempts) * 3
        threat_score += len(self.brute_force_attempts) * 2

        if threat_score == 0:
            return "LOW"
        elif threat_score < 5:
            return "MEDIUM"
        else:
            return "HIGH"
