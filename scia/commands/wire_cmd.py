import json
import typer
from pathlib import Path
from scia.core.registry import Registry
from scia.core.wiring.injector import scan_and_inject

app = typer.Typer(help="Wire features into an existing Bounded Context.")

RULES_FILE = Path(__file__).resolve().parent.parent / "wire_rules.json"

def wire(
    context_name: str = typer.Argument(..., help="Bounded Context name"),
    feature: str = typer.Option(..., "--feature", "-f", help="Feature to wire (command/query/db/ui)"),
    registry_path: str = typer.Option(None, "--registry", help="Path to scia_registry.json"),
    rules_path: str = typer.Option(None, "--rules", help="Path to wire rules JSON"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Don't write files, only show changes")
):
    cwd = Path.cwd()
    registry_file = Path(registry_path) if registry_path else cwd / "scia_registry.json"
    registry = Registry(registry_file)

    ctx_path = registry.get_context(context_name)
    if not ctx_path:
        typer.echo(f"[ERROR] Context '{context_name}' not found in registry ({registry_file}). Run rescan or new first.")
        raise typer.Exit(1)

    context_root = Path(cwd / context_name)
    if not context_root.exists():
        typer.echo(f"[ERROR] Context folder not found: {context_root}")
        raise typer.Exit(1)

    rules_file = Path(rules_path) if rules_path else RULES_FILE
    if not rules_file.exists():
        typer.echo(f"[ERROR] Rules file not found: {rules_file}")
        raise typer.Exit(1)

    rules = json.loads(rules_file.read_text(encoding="utf-8"))

    total_changed = []
    for rule in rules:
        block_id = rule.get("id")
        mapping = rule.get("mapping", {})
        template = mapping.get(feature)
        lines = [template.format(name=context_name)] if template else []

        changed = scan_and_inject(context_root, block_id, lines, dry_run=dry_run)
        for p in changed:
            typer.echo(f"[WIRE] {block_id}: {p}")
        total_changed.extend(changed)

    if dry_run:
        typer.echo(f"[DRY-RUN] Would change {len(total_changed)} files.")
    else:
        typer.echo(f"[OK] Feature '{feature}' wired in context '{context_name}' ({context_root} {len(total_changed)} files changed).")
