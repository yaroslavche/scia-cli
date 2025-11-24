from pathlib import Path
from scia.core.wiring.markers import INCLUDE_START, INCLUDE_END, WIRING_START, WIRING_END, find_block


def inject_into_file(path: Path, includes: list = None, wiring: list = None):
    text = path.read_text(encoding="utf-8")
    new_text = text
    if includes:
        block = find_block(text, INCLUDE_START, INCLUDE_END)
        insert = "\n".join(includes) + "\n"
        if block:
            s, e, _ = block
            new_text = new_text[:s] + INCLUDE_START + "\n" + insert + INCLUDE_END + new_text[e:]
        else:
            new_text = insert + "\n" + new_text
    if wiring:
        text2 = new_text
        block = find_block(text2, WIRING_START, WIRING_END)
        insert2 = "\n".join(wiring) + "\n"
        if block:
            s, e, _ = block
            new_text = text2[:s] + WIRING_START + "\n" + insert2 + WIRING_END + text2[e:]
        else:
            new_text = text2 + "\n" + insert2
    path.write_text(new_text, encoding="utf-8")
    return True
