from pathlib import Path
from scia.core.renderer import Renderer
from scia.core.writer import FileWriter, write
from scia.core.registry import Registry


class ContextGenerator:
    def __init__(self, project_root: Path, registry: Registry, dry_run: bool = False):
        self.project_root = project_root
        self.registry = registry
        package_dir = Path(__file__).resolve().parent.parent
        self.renderer = Renderer(package_dir)
        self.writer = FileWriter()
        self.dry_run = dry_run

    def generate(self, name: str, flags: dict) -> bool:
        if not name or not name[0].isupper():
            return False
        if self.registry.get_context(name):
            return False

        lower = name.lower()
        ctx = {
            "ContextName": name,
            "contextName": name[0].lower() + name[1:],
            "lower_context_name": lower,
            "snake_case_context": ''.join(['_' + c.lower() if c.isupper() else c for c in name]).lstrip('_'),
            **flags
        }

        root = self.project_root
        base = root / lower
        to_create = [
            (base / "CMakeLists.txt", "context/CMakeLists.txt.j2"),
            (base / "include" / "application" / "composition" / f"{name}Context.hpp", "context/include/Context.hpp.j2"),
            (base / "src" / "application" / "composition" / f"{name}Context.cpp", "context/src/Context.cpp.j2"),
            # (base / "include" / "domain" / "aggregate" / f"{name}.hpp", "context/include/domain/Aggregate.hpp.j2"),
            # (base / "src" / "domain" / f"{name}Factory.cpp", "context/src/domain/Factory.cpp.j2"),
        ]

        if flags.get("needs_query_service"):
            to_create += [
                # (base / "include" / "application" / f"{name}QueryService.hpp", "context/include/QueryService.hpp.j2"),
                # (base / "src" / "application" / f"{name}QueryService.cpp", "context/src/QueryService.cpp.j2"),
            ]
        if flags.get("needs_command_service"):
            to_create += [
                # (base / "include" / "application" / f"{name}CommandService.hpp", "context/include/CommandService.hpp.j2"),
                # (base / "src" / "application" / f"{name}CommandService.cpp", "context/src/CommandService.cpp.j2"),
            ]
        if flags.get("needs_database"):
            to_create += [
                # (base / "include" / "infrastructure" / "sqlite" / f"Sqlite{name}Repository.hpp", "context/include/infrastructure/SqliteRepository.hpp.j2"),
                # (base / "src" / "infrastructure" / "sqlite" / f"Sqlite{name}Repository.cpp", "context/src/infrastructure/SqliteRepository.cpp.j2"),
            ]
        if flags.get("needs_ui"):
            to_create += [
                # (base / "include" / "ui" / "viewmodel" / f"{name}ViewModel.hpp", "context/include/ui/ViewModel.hpp.j2"),
                # (base / "src" / "ui" / "viewmodel" / f"{name}ViewModel.cpp", "context/src/ui/ViewModel.cpp.j2"),
                # (root / "qml" / "Page" / name / f"{name}.qml", "context/qml/Page.qml.j2"),
            ]

        for out_path, tpl in to_create:
            try:
                rendered = self.renderer.render(tpl, ctx)
                write(out_path, rendered, dry_run=self.dry_run)
            except Exception as e:
                print(f"ERROR generating {out_path} from {tpl}: {e}")
                return False

        info = {"path": str(base), "features": [k for k, v in flags.items() if v]}
        self.registry.add_context(name, info)
        return True
