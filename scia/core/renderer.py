from jinja2 import Environment, FileSystemLoader, select_autoescape
from pathlib import Path


class Renderer:
    def __init__(self, templates_path: Path = None):
        self.templates_path = templates_path or Path(__file__).parent.parent / "templates"
        self.env = Environment(
            loader=FileSystemLoader(self.templates_path),
            trim_blocks=True,
            lstrip_blocks=True,
            keep_trailing_newline=True
        )

    def render(self, template_name: str, context: dict) -> str:
        template = self.env.get_template(template_name)
        return template.render(context)
