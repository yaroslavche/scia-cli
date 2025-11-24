from pathlib import Path


def analyze_structure(root: Path) -> dict:
    structure = {"application": [], "domain": [], "infrastructure": [], "ui": [], "qml": []}
    inc = root / "include"
    src = root / "src"
    if inc.exists():
        for p in inc.rglob("*.hpp"):
            parts = p.relative_to(inc).parts
            if "application" in parts:
                structure["application"].append(str(p.relative_to(root)))
            if "domain" in parts:
                structure["domain"].append(str(p.relative_to(root)))
            if "infrastructure" in parts:
                structure["infrastructure"].append(str(p.relative_to(root)))
            if "ui" in parts:
                structure["ui"].append(str(p.relative_to(root)))
    if src.exists():
        for p in src.rglob("*.cpp"):
            parts = p.relative_to(src).parts
            if "application" in parts:
                structure["application"].append(str(p.relative_to(root)))
            if "domain" in parts:
                structure["domain"].append(str(p.relative_to(root)))
            if "infrastructure" in parts:
                structure["infrastructure"].append(str(p.relative_to(root)))
            if "ui" in parts:
                structure["ui"].append(str(p.relative_to(root)))
    qml = root.parent / "qml"
    if qml.exists():
        for p in qml.rglob("*.qml"):
            structure["qml"].append(str(p.relative_to(root.parent)))
    return structure
