from __future__ import annotations
import time
from typing import Any, Dict

class Logger:
    def info(self, msg: str) -> None:
        print(f"[INFO] {time.strftime('%Y-%m-%d %H:%M:%S')} - {msg}")

    def debug(self, msg: str) -> None:
        print(f"[DEBUG] {time.strftime('%Y-%m-%d %H:%M:%S')} - {msg}")

    def warn(self, msg: str) -> None:
        print(f"[WARN] {time.strftime('%Y-%m-%d %H:%M:%S')} - {msg}")

    def error(self, msg: str) -> None:
        print(f"[ERROR] {time.strftime('%Y-%m-%d %H:%M:%S')} - {msg}")
