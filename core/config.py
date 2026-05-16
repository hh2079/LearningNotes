import json
import os

DEFAULT_CONFIG = {
    "notes_dir": "D:\\学习笔记",
    "window_width": 900,
    "window_height": 650,
}

ALLOWED_KEYS = set(DEFAULT_CONFIG.keys())


class Config:
    def __init__(self, config_path=None):
        if config_path is None:
            base = os.path.dirname(os.path.abspath(__file__))
            config_path = os.path.join(base, "..", ".config.json")
        self._path = config_path
        self._data = dict(DEFAULT_CONFIG)
        self._load()

    def _load(self):
        if os.path.exists(self._path):
            with open(self._path, "r", encoding="utf-8") as f:
                saved = json.load(f)
                for k in ALLOWED_KEYS:
                    if k in saved:
                        self._data[k] = saved[k]

    def get(self, key):
        if key not in ALLOWED_KEYS:
            raise KeyError(f"Unknown config key: {key}")
        return self._data[key]

    def set(self, key, value):
        if key not in ALLOWED_KEYS:
            raise KeyError(f"Unknown config key: {key}")
        self._data[key] = value

    def save(self):
        with open(self._path, "w", encoding="utf-8") as f:
            json.dump(self._data, f, ensure_ascii=False, indent=2)
