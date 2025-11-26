from __future__ import annotations
import uuid
from typing import Dict, Any

class Planner:
    """Planner agent: creates a plan based on user input and session memory."""
    def __init__(self, memory: Any = None):
        self.memory = memory

    def create_plan(self, user_input: str, attachments: Dict[str, Any] | None = None) -> Dict[str, Any]:
        plan_id = str(uuid.uuid4())
        plan = {
            "plan_id": plan_id,
            "user_input": user_input,
            "attachments": list(attachments.keys()) if attachments else [],
            "tasks": [
                {"task_id": f"{plan_id}-t1", "type": "doc_parse", "detail": "Parse documents"},
                {"task_id": f"{plan_id}-t2", "type": "process_map", "detail": "Map SAP process"},
                {"task_id": f"{plan_id}-t3", "type": "tosca_generate", "detail": "Generate Tosca modules"},
                {"task_id": f"{plan_id}-t4", "type": "test_orchestrate", "detail": "Create test cases"},
                {"task_id": f"{plan_id}-t5", "type": "evaluate", "detail": "Evaluate artifacts"}
            ],
            "preferences": self.memory.get('preferences') if self.memory else {}
        }
        return plan

    def summarize_plan(self, plan: Dict[str, Any]) -> str:
        return f"Plan {plan['plan_id']} with {len(plan['tasks'])} tasks created."
