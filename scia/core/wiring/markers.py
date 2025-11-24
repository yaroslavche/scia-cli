import re

INCLUDE_START = r"// <scia:includes>"
INCLUDE_END = r"// </scia:includes>"
WIRING_START = r"// <scia:wiring>"
WIRING_END = r"// </scia:wiring>"


def find_block(text: str, start_marker: str, end_marker: str):
    pattern = re.compile(re.escape(start_marker) + r"(.*?)" + re.escape(end_marker), re.DOTALL)
    m = pattern.search(text)
    if m:
        return m.start(), m.end(), m.group(1)
    return None
