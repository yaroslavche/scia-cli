from pathlib import Path
from scia.core.templates import Templates


class Renderer:
    def __init__(self, package_dir: Path):
        self.templates = Templates(package_dir)

    def render(self, template_name: str, context: dict) -> str:
        return self.templates.render(template_name, context)
