"""
JSON Exporter - eksport wyników analizy do plików JSON

"""

import json
from typing import Dict, Any
from datetime import datetime
from src.models import SecurityReport


class JSONExporter:
    def export(self, stats: Dict[str, Any], report: SecurityReport, filepath: str) -> None:
        results = {
            'analysis_timestamp': datetime.now().isoformat(),
            'statistics': stats,
            'security_report': report.to_dict()
        }

        try:
            with open(filepath, 'w', encoding='utf-8') as file:
                json.dump(results, file, indent=2, ensure_ascii=False)
            print(f"[OK] Wyniki zapisane do {filepath}")
        except Exception as e:
            print(f"[ERROR] Błąd podczas zapisu do JSON: {e}")
