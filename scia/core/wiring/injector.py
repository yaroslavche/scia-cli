import os
import re
from pathlib import Path
from typing import List


def scan_and_inject(context_root: Path, block_id: str, lines: List[str], dry_run: bool = False):
    start = f"// <wire:{block_id}>"
    end = f"// </wire:{block_id}>"

    injected = "\n".join(lines).rstrip()

    block_re = re.compile(
        rf"^[ \t]*{re.escape(start)}\s*\n"
        rf"([\s\S]*?)"
        rf"^[ \t]*{re.escape(end)}\s*$",
        re.MULTILINE
    )

    changed = []

    for root, _, files in os.walk(context_root):
        for name in files:
            path = Path(root) / name
            try:
                content = path.read_text(encoding="utf-8")
            except:
                continue

            original = content

            content = block_re.sub(injected + "\n" if injected else "", content)

            if content != original:
                changed.append(str(path))
                if not dry_run:
                    path.write_text(content, encoding="utf-8")

    return changed
