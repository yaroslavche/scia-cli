import typer
from pathlib import Path
from scia.core.registry import Registry

app = typer.Typer(help="Rescan project and rebuild registry")


def rescan():
    project_root = Path.cwd()
    registry_path = Path(__file__).resolve().parent.parent / "registry.json"
    registry = Registry(registry_path)
    contexts = registry.scan_project(project_root)
    registry.replace_all(contexts)
    typer.echo(f"[INFO] Scan finished. Found contexts: {contexts}")
    typer.echo(f"[INFO] Registry rebuilt with {len(contexts)} contexts at {registry_path}")
