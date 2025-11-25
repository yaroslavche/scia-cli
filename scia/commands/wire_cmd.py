import json
from pathlib import Path
import typer
from scia.core.registry import Registry
from scia.core.wiring.injector import scan_and_inject

app = typer.Typer(help="Wire features into an existing Bounded Context.")

RULES_FILE = Path(__file__).resolve().parent.parent / "wire_rules.json"


def wire(
        context_name: str,
        feature: str = typer.Option(...),
        registry_path: str = None,
        rules_path: str = None
):
    project_root = Path.cwd()

    registry_file = Path(registry_path) if registry_path else project_root / "scia" / "registry.json"
    registry = Registry(registry_file)

    rules_file = Path(rules_path) if rules_path else RULES_FILE
    rules = json.loads(rules_file.read_text(encoding="utf-8"))

    for rule in rules:
        block_id = rule["id"]

        if feature in rule["mapping"]:
            template = rule["mapping"][feature]
            lines = [template.format(name=context_name)]
        else:
            lines = []

        scan_and_inject(project_root / context_name, block_id, lines)

    typer.echo(f"[OK] Feature '{feature}' wired in {project_root / context_name}")
