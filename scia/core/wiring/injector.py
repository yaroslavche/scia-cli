import re
from pathlib import Path


def inject_into_file(path: Path, block_id: str, lines: list[str]):
    start_marker = f"// <wire:{block_id}>"
    end_marker = f"// </wire:{block_id}>"

    text = path.read_text(encoding="utf-8")

    pattern = re.compile(
        re.escape(start_marker) + r"(.*?)" + re.escape(end_marker),
        re.DOTALL
    )

    if not pattern.search(text):
        return False

    replacement = ""
    if lines:
        replacement = "\n".join(lines)

    # замінюємо блок на контент без маркерів
    new_text = pattern.sub(replacement, text)

    path.write_text(new_text, encoding="utf-8")
    return True


def scan_and_inject(root: Path, block_id: str, lines: list[str]):
    markers = [
        f"// <wire:{block_id}>",
        f"// </wire:{block_id}>"
    ]

    for path in root.rglob("*"):
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except:
            continue

        if markers[0] in text and markers[1] in text:
            inject_into_file(path, block_id, lines)
