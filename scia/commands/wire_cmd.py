import typer
from pathlib import Path
from scia.core.registry import Registry
from scia.core.wiring.injector import inject_into_file
from scia.core.wiring.cmake_injector import ensure_add_subdirectory
from scia.utils.log import info, error


def wire(
        name: str = typer.Argument(..., help="Context name (PascalCase)"),
        project_root: str = typer.Option(".", "--root", "-r", help="Project root"),
        feature: str = typer.Option("includes", "--feature", "-f", help="Feature to wire: includes|qml|services|cmake"),
        registry_file: str = typer.Option(None, "--registry", help="Path to registry.json")
):
    root_path = Path(project_root).resolve()
    reg_path = Path(registry_file) if registry_file else Path(__file__).resolve().parent.parent / "registry.json"
    registry = Registry(reg_path)
    ctx = registry.get_context(name)
    if not ctx:
        error(f"Context '{name}' not found in registry ({reg_path}). Run rescan or new first.")
        raise typer.Exit(code=1)
    ctx_root = Path(ctx["root"])
    if feature == "cmake":
        main_cmake = root_path / "CMakeLists.txt"
        changed = ensure_add_subdirectory(main_cmake, ctx_root.name)
        if changed:
            info(f"Added add_subdirectory({ctx_root.name}) to {main_cmake}")
        else:
            info(f"{ctx_root.name} already present in {main_cmake}")
        return
    header = ctx_root / "include" / "application" / "composition" / f"{name}Context.hpp"
    if not header.exists():
        error(f"Header not found for context wiring: {header}")
        raise typer.Exit(code=1)
    includes = []
    wiring = []
    if feature == "includes":
        includes.append(f'#include "{name}ViewModel.hpp"')
    if feature == "qml":
        qml_stub = f'// qml: register QML types for {name}'
        wiring.append(qml_stub)
    if feature == "services":
        wiring.append(f"// services: register {name} services in DI container")
    injected = inject_into_file(header, includes=includes if includes else None, wiring=wiring if wiring else None)
    if injected:
        info(f"Wired feature '{feature}' into {header}")
    else:
        error(f"Failed to inject into {header}")
        raise typer.Exit(code=1)
