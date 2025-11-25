import typer
from pathlib import Path
from scia.core.registry import Registry
from scia.core.context_generator import ContextGenerator

app = typer.Typer(help="Add new context")


def new(
        name: str = typer.Argument(..., help="Bounded Context name, PascalCase"),
        command: bool = typer.Option(True, "--command/--no-command", help="Generate CommandService"),
        query: bool = typer.Option(True, "--query/--no-query", help="Generate QueryService"),
        db: bool = typer.Option(True, "--db/--no-db", help="Generate DB infra"),
        ui: bool = typer.Option(True, "--ui/--no-ui", help="Generate ViewModel + QML"),
        dry_run: bool = typer.Option(False, "--dry-run", help="Show files that would be created"),
        templates_path: str = typer.Option(None, "--templates-path", help="Path to templates"),
        output_path_prefix: str = typer.Option(".", "--out", help="Output path prefix for contexts")
):
    project_root = Path.cwd()
    registry_path = Path(__file__).resolve().parent.parent.parent / "scia_registry.json"
    registry = Registry(registry_path)
    gen = ContextGenerator(
        project_root,
        registry,
        Path(templates_path) if templates_path else None,
        Path(output_path_prefix) if output_path_prefix else None
    )
    gen.dry_run = dry_run
    flags = {
        "needs_command_service": command,
        "needs_query_service": query,
        "needs_database": db,
        "needs_ui": ui
    }
    ok = gen.generate(name, flags)
    if ok:
        typer.echo(f"[OK] Context '{name}' generated")
    else:
        typer.echo(f"[FAILED] Context '{name}' not generated")
