from pathlib import Path
import typer
from scia.core.context_generator import ContextGenerator
from scia.core.registry import Registry

app = typer.Typer(add_completion=True)

PACKAGE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = Path.cwd()
REGISTRY_PATH = PACKAGE_DIR / "registry.json"

registry = Registry(REGISTRY_PATH)
generator = ContextGenerator(PROJECT_ROOT, registry)


@app.command()
def new_context(
        name: str = typer.Argument(..., help="Bounded Context name, PascalCase"),
        command: bool = typer.Option(True, "--command/--no-command", help="Generate CommandService"),
        query: bool = typer.Option(True, "--query/--no-query", help="Generate QueryService"),
        db: bool = typer.Option(True, "--db/--no-db", help="Generate DB infra"),
        ui: bool = typer.Option(True, "--ui/--no-ui", help="Generate ViewModel + QML"),
        dry_run: bool = typer.Option(False, "--dry-run", help="Show files that would be created")
):
    cfg = {
        "needs_command_service": command,
        "needs_query_service": query,
        "needs_database": db,
        "needs_ui": ui
    }
    generator.dry_run = dry_run
    created = generator.generate(name, cfg)
    if created:
        print(f"Context {name} generated.")
    else:
        print(f"Context {name} skipped or failed.")


@app.command()
def list_contexts():
    items = registry.list_contexts()
    if not items:
        print("No contexts registered.")
        raise typer.Exit()
    for n, v in items.items():
        print(f"{n} - path: {v.get('path')} features: {v.get('features')}")


@app.command()
def show(name: str):
    ctx = registry.get_context(name)
    if not ctx:
        print(f"Context {name} not found")
        raise typer.Exit(code=1)
    print(f"{name} => {ctx}")
