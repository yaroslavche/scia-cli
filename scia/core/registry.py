from pathlib import Path
import json
from typing import Dict, Optional, Any


class Registry:
    def __init__(self, path: Path):
        self.path = Path(path)
        if not self.path.exists():
            self._data: Dict[str, Any] = {"contexts": {}}
            self._save()
        else:
            self._load()

    def _load(self) -> None:
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                self._data = json.load(f)
        except Exception:
            self._data = {"contexts": {}}
            self._save()

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2, ensure_ascii=False)

    def list_contexts(self) -> Dict[str, Any]:
        return self._data.get("contexts", {})

    def get_context(self, name: str) -> Optional[Dict[str, Any]]:
        return self._data.get("contexts", {}).get(name)

    def add_context(self, name: str, info: Dict[str, Any]) -> None:
        self._data.setdefault("contexts", {})[name] = info
        self._save()

    def remove_context(self, name: str) -> None:
        if name in self._data.get("contexts", {}):
            del self._data["contexts"][name]
            self._save()

    def replace_all(self, data: Dict[str, Any]) -> None:
        self._data = {"contexts": data}
        self._save()

    def scan_project(self, root: Path):
        contexts = {}

        for path in root.iterdir():
            if path.is_dir():
                context_name = path.name
                if context_name in ("scia", ".git", ".idea", "__pycache__"):
                    continue

                header = path / "include" / "application" / "composition" / f"{context_name}Context.hpp"
                if header.exists():
                    contexts[context_name] = {
                        "path": str(path)
                    }

        return contexts
