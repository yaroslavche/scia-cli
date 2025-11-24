from pathlib import Path
from scia.core.scanner.cmake_parser import parse_cmake
from scia.core.scanner.structure_analyzer import analyze_structure
from typing import Dict
from scia.utils.log import info


def scan_project(root: Path, output_prefix: Path = Path(".")) -> Dict:
    contexts = {}
    for p in root.iterdir():
        if p.is_dir():
            # detect context by presence of CMakeLists.txt or include/src layout
            cm = p / "CMakeLists.txt"
            has_layout = (p / "include").exists() or (p / "src").exists()
            if cm.exists() or has_layout:
                name = p.name[0].upper() + p.name[1:]
                cmake_meta = {}
                if cm.exists():
                    try:
                        cmake_meta = parse_cmake(cm)
                    except Exception:
                        cmake_meta = {}
                structure = analyze_structure(p)
                contexts[name] = {
                    "root": str(p),
                    "cmake": cmake_meta,
                    "structure": structure
                }
    info(f"Scan finished. Found contexts: {list(contexts.keys())}")
    return contexts
