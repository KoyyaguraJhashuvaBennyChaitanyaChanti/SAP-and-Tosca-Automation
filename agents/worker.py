from __future__ import annotations
from typing import Dict, Any, List
import time
from project.tools.tools import Tools

class Worker:
    """Generic Worker that delegates to specialized worker functions."""
    def __init__(self):
        self.tools = Tools()

    def parse_document(self, file_path: str) -> Dict[str, Any]:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
        except Exception:
            text = f"[binary or non-text file: {file_path}]"
        result = {"doc_id": file_path, "text_excerpt": text[:200], "confidence": 0.9}
        return result

    def map_process(self, plan: Dict[str, Any]) -> Dict[str, Any]:
        text = plan.get('user_input', '')
        steps: List[str] = []
        if 'sales' in text.lower() or 'order' in text.lower():
            steps.extend(['Create Sales Order', 'Create Delivery', 'Post Goods Issue', 'Create Billing'])
        if 'purchase' in text.lower() or 'po' in text.lower():
            steps.extend(['Create Purchase Order', 'Goods Receipt', 'Invoice Verification'])
        if 'ewm' in text.lower() or 'warehouse' in text.lower():
            steps.append('EWM: Create Handling Unit / Confirm WT')
        if not steps:
            steps = ['Analyze business flow', 'Identify SAP documents']
        return {"process_map": steps, "confidence": 0.85}

    def generate_tosca_modules(self, process_map: Dict[str, Any]) -> Dict[str, Any]:
        modules = []
        for idx, step in enumerate(process_map.get('process_map', []), start=1):
            modules.append({
                "module_id": f"M-{idx}",
                "name": step,
                "fields": [
                    {"field_name": "Customer", "action": "set", "locator_hint": "xpath://*[@id='cust']"},
                    {"field_name": "Material", "action": "set", "locator_hint": "xpath://*[@id='mat']"}
                ]
            })
        return {"modules": modules, "format": "tosca_csv_like", "confidence": 0.8}

    def orchestrate_tests(self, modules_artifact: Dict[str, Any]) -> Dict[str, Any]:
        modules = modules_artifact.get('modules', [])
        steps = []
        for m in modules:
            steps.append({"module_id": m['module_id'], "action_sequence": ["open", "set_fields", "save"]})
        testcases = [
            {"testcase_id": "TC-1", "title": "Happy Path", "steps": steps},
            {"testcase_id": "TC-2", "title": "Negative - Insufficient Stock", "steps": steps}
        ]
        return {"testcases": testcases, "confidence": 0.75}

    def extract_master_data(self, plan: Dict[str, Any]) -> Dict[str, Any]:
        md = {"Customer": ["CUST01"], "Material": ["MAT01"], "Plant": ["1000"]}
        return {"master_data": md, "confidence": 0.9}

    def perform_task(self, task: Dict[str, Any], plan: Dict[str, Any], attachments: Dict[str, str] | None = None) -> Dict[str, Any]:
        ttype = task.get('type')
        time.sleep(0.1)
        if ttype == 'doc_parse' and attachments:
            results = {k: self.parse_document(v) for k, v in attachments.items()}
            return {"task_id": task['task_id'], "result": results}
        if ttype == 'process_map':
            return {"task_id": task['task_id'], "result": self.map_process(plan)}
        if ttype == 'tosca_generate':
            process_map = plan.get('process_map') or {"process_map": []}
            return {"task_id": task['task_id'], "result": self.generate_tosca_modules(process_map)}
        if ttype == 'test_orchestrate':
            modules = plan.get('modules_artifact') or {"modules": []}
            return {"task_id": task['task_id'], "result": self.orchestrate_tests(modules)}
        if ttype == 'data_requirements':
            return {"task_id": task['task_id'], "result": self.extract_master_data(plan)}
        return {"task_id": task['task_id'], "result": {"note": "unknown task type"}}
