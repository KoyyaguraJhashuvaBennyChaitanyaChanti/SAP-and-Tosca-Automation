from __future__ import annotations
from typing import Dict, Any
import uuid
import time

def make_message(from_agent: str, to_agent: str, plan_id: str, task_id: str, payload: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "message_id": str(uuid.uuid4()),
        "timestamp": time.time(),
        "from": from_agent,
        "to": to_agent,
        "plan_id": plan_id,
        "task_id": task_id,
        "type": "TASK",
        "payload": payload,
    }
