from __future__ import annotations
from typing import Any, Dict
import time

class SessionMemory:
    """Manages session-specific data for agents."""
    def __init__(self):
        self.store: Dict[str, Any] = {}
        self.created_at = time.time()

    def get(self, key: str, default: Any = None) -> Any:
        return self.store.get(key, default)

    def set(self, key: str, value: Any) -> None:
        self.store[key] = value

    def delete(self, key: str) -> None:
        if key in self.store:
            del self.store[key]

    def dump(self) -> Dict[str, Any]:
        return dict(self.store)
