from pathlib import Path


class FileWriter:
    def write(self, path: Path, content: str, dry_run: bool = False) -> None:
        if dry_run:
            print(f"DRY-RUN. Would create: {path}")
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Created {path}")
