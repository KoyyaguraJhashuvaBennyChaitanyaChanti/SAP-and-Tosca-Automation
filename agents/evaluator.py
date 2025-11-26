from __future__ import annotations
from typing import Dict, Any
from project.core.observability import Logger

class Evaluator:
    def __init__(self):
        self.logger = Logger()

    def evaluate(self, artifacts: Dict[str, Any]) -> Dict[str, Any]:
        modules = artifacts.get('modules_artifact', {}).get('modules', [])
        testcases = artifacts.get('testcases_artifact', {}).get('testcases', [])
        issues = []
        if not modules:
            issues.append('No modules generated')
        if not testcases:
            issues.append('No test cases generated')
        score = 100 - (len(issues) * 40)
        report = {
            'issues': issues,
            'score': max(0, score),
            'summary': 'Evaluation completed',
        }
        self.logger.info(f"Evaluation report: {report}")
        return report
