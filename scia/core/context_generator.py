from pathlib import Path
from scia.core.renderer import Renderer
from scia.core.writer import FileWriter


class ContextGenerator:
    def __init__(self, project_root: Path, registry, templates_path: Path = None, output_path_prefix: Path = None):
        self.project_root = project_root
        self.registry = registry
        self.templates_path = templates_path
        self.output_path_prefix = output_path_prefix or project_root
        self.dry_run = False
        self.renderer = Renderer(self.templates_path)
        self.writer = FileWriter()

    def generate(self, name: str, flags: dict) -> bool:
        context_data = {
            "ContextName": name,
            "contextName": name[0].lower() + name[1:],
            "lower_context_name": name.lower(),
            "snake_case_context": self._camel_to_snake(name),
            "needs_command_service": flags.get("needs_command_service", True),
            "needs_query_service": flags.get("needs_query_service", True),
            "needs_database": flags.get("needs_database", True),
            "needs_ui": flags.get("needs_ui", True)
        }

        files_to_generate = [
            ("CMakeLists.txt", "context/CMakeLists.txt.j2"),
            (f"include/application/composition/{name}Context.hpp", "context/include/Context.hpp.j2"),
            (f"src/application/composition/{name}Context.cpp", "context/src/Context.cpp.j2")
        ]

        success = True
        for output_rel_path, template_name in files_to_generate:
            output_path = self.output_path_prefix / context_data["lower_context_name"] / output_rel_path
            output_dir = output_path.parent
            output_dir.mkdir(parents=True, exist_ok=True)
            try:
                content = self.renderer.render(template_name, context_data)
                if not self.dry_run:
                    self.writer.write(output_path, content, self.dry_run)
            except Exception as e:
                success = False
        return success

    def _camel_to_snake(self, name: str) -> str:
        import re
        name = name.replace(" ", "")
        name = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
        return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name).lower()
