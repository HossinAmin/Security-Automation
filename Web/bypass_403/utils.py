import os
import json
from datetime import datetime


class ReportWriter:

    def __init__(self, target_url):
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        results_dir = os.path.join(os.path.dirname(__file__), '..', 'scan_results')
        os.makedirs(results_dir, exist_ok=True)
        self.file_path = os.path.join(results_dir, f'bypass_403_{timestamp}.json')
        self.bypassed = []
        self.failed = []

        self.report = {
            "target": target_url,
            "date": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "total_attempts": 0,
            "bypassed_count": 0,
            "failed_count": 0,
            "bypassed": self.bypassed,
            "failed": self.failed
        }

        self._flush()

    def add_result(self, result):
        if result['status_code'] == 403:
            self.failed.append(result)
        else:
            self.bypassed.append(result)

        self.report['total_attempts'] = len(self.bypassed) + len(self.failed)
        self.report['bypassed_count'] = len(self.bypassed)
        self.report['failed_count'] = len(self.failed)

        self._flush()

    def _flush(self):
        with open(self.file_path, 'w') as f:
            json.dump(self.report, f, indent=2)
