from scia.core.registry import Registry
from pathlib import Path
import typer

app = typer.Typer(help="Rescan project and rebuild registry")


def rescan():
    project_root = Path.cwd()
    registry_path = Path(__file__).resolve().parent.parent.parent / "scia_registry.json"

    registry = Registry(registry_path)
    contexts = registry.scan_project(project_root)
    registry.replace_all(contexts)

    typer.echo(f"[INFO] Found contexts:")
    for c in contexts:
        typer.echo(f"  - {c}")

    typer.echo(f"[INFO] Registry rebuilt with {len(contexts)} contexts at {registry_path}")
