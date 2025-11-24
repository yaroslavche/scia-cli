import typer
from pathlib import Path
from scia.core.scanner.scanner import scan_project
from scia.core.registry import Registry
from scia.utils.log import info, error
import json

def rescan(
    project_root: str = typer.Option(".", "--root", "-r", help="Project root to scan"),
    output_prefix: str = typer.Option(".", "--out-prefix", "-o", help="Output prefix for contexts"),
    registry_file: str = typer.Option(None, "--registry", help="Path to registry.json (defaults to package registry)")
):
    root = Path(project_root).resolve()
    reg_path = Path(registry_file) if registry_file else Path(__file__).resolve().parent.parent / "registry.json"
    registry = Registry(reg_path)
    try:
        contexts = scan_project(root, Path(output_prefix))
        registry.replace_all(contexts)
        info(f"Registry rebuilt with {len(contexts)} contexts at {reg_path}")
    except Exception as e:
        error(f"Rescan failed: {e}")
        raise typer.Exit(code=1)
