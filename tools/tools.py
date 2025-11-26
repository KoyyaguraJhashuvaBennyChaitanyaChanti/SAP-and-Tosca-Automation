from __future__ import annotations
from typing import Dict, Any

class Tools:
    """Utility functions for agents."""
    def __init__(self):
        pass

    def summarize(self, text: str, max_len: int = 200) -> str:
        return text[:max_len] + ("..." if len(text) > max_len else "")

    def ocr_placeholder(self, file_path: str) -> str:
        return f"[OCR text from {file_path}]"

    def tosca_template(self, module: Dict[str, Any]) -> Dict[str, Any]:
        return {"csv_rows": [module]}

    def rules_check(self, artifacts: Dict[str, Any]) -> Dict[str, Any]:
        return {"passed": True, "notes": []}
