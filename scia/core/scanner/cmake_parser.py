import re
from pathlib import Path


def parse_cmake(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    result = {}
    m = re.search(r"add_library\s*\(\s*([A-Za-z0-9_:-]+)", text)
    if m:
        result["target"] = m.group(1).strip()
    includes = re.findall(r"target_include_directories\s*\(\s*([A-Za-z0-9_:-]+)\s+PUBLIC\s+([^)]+)\)", text)
    if includes:
        result["includes"] = [inc.strip() for _, incs in includes for inc in re.split(r"\s+", incs) if inc.strip()]
    sources = re.findall(r"target_sources\s*\(\s*([A-Za-z0-9_:-]+)\s+PRIVATE\s+([^)]+)\)", text)
    if sources:
        files = []
        for _, group in sources:
            parts = re.split(r"\s+", group.strip())
            files += [p.strip() for p in parts if p.strip()]
        result["sources"] = files
    deps = re.findall(r"target_link_libraries\s*\(\s*([A-Za-z0-9_:-]+)\s+PRIVATE\s+([^)]+)\)", text)
    if deps:
        ds = []
        for _, group in deps:
            ds += [p.strip() for p in re.split(r"\s+", group.strip()) if p.strip()]
        result["deps"] = ds
    return result
