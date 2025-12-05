from dataclasses import dataclass
from pathlib import Path
from typing import List, Dict


@dataclass
class ContextInstance:
    name: str
    root: Path
    files_to_generate: List[tuple]  # (output_rel_path, template_path)
    replace_map: Dict[str, List[str]]  # block_id → replacement lines

    @property
    def context_dir(self) -> Path:
        return self.root / self.name
