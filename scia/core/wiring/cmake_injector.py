from pathlib import Path


def ensure_add_subdirectory(root_cmake: Path, subdir: str):
    text = root_cmake.read_text(encoding="utf-8") if root_cmake.exists() else ""
    line = f"add_subdirectory({subdir})"
    if line not in text:
        with open(root_cmake, "a", encoding="utf-8") as f:
            f.write("\n" + line + "\n")
        return True
    return False
