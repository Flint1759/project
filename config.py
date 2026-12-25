"""Singleton: one set of runtime settings for this Python process."""

import os
import secrets
from pathlib import Path
from threading import Lock


class Config:
    _instance = None
    _lock = Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                obj = super().__new__(cls)
                obj.host = "127.0.0.1"
                obj.port = 5841
                obj.secret = os.getenv("GROVE_SECRET") or secrets.token_hex(32)
                cls._instance = obj
            return cls._instance

    def database(self):
       
        home = Path(os.getenv("LOCALAPPDATA") or Path.home())
        data = Path(os.getenv("GROVE_DATA") or home / "GroveMVC")
        data.mkdir(parents=True, exist_ok=True)
        return data / "delivery.sqlite"
