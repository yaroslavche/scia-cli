from jinja2 import Environment, FileSystemLoader, select_autoescape
from pathlib import Path


class Templates:
    def __init__(self, package_dir: Path):
        self.pkg_templates = package_dir / "templates"
        loader = FileSystemLoader(str(self.pkg_templates))
        self.env = Environment(
            loader=loader,
            autoescape=select_autoescape([]),
            trim_blocks=True,
            lstrip_blocks=True,
            keep_trailing_newline=True
        )

    def render(self, template_name: str, ctx: dict) -> str:
        tpl = self.env.get_template(template_name)
        return tpl.render(**ctx)
