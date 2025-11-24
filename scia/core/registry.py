import json
from pathlib import Path
from typing import Dict, Optional


class Registry:
    def __init__(self, path: Path):
        self.path = path
        if not self.path.exists():
            self._data = {"contexts": {}}
            self._save()
        else:
            self._load()

    def _load(self):
        with open(self.path, "r", encoding="utf-8") as f:
            self._data = json.load(f)

    def _save(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2)

    def list_contexts(self) -> Dict:
        return self._data.get("contexts", {})

    def get_context(self, name: str) -> Optional[Dict]:
        return self._data.get("contexts", {}).get(name)

    def add_context(self, name: str, info: Dict):
        self._data.setdefault("contexts", {})[name] = info
        self._save()
