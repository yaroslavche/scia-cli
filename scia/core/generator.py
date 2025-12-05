from scia.core.renderer import Renderer
from scia.core.wiring.injector import scan_and_inject
from scia.core.writer import FileWriter


class Generator:
    def __init__(self, dry_run=False, templates_path=None):
        self.renderer = Renderer(templates_path)
        self.writer = FileWriter()
        self.dry_run = dry_run

    def generate_instance(self, instance):
        generated_files = []

        # 1) render -> write
        for rel_path, tpl in instance.files_to_generate:
            out_path = instance.context_dir / rel_path
            out_path.parent.mkdir(parents=True, exist_ok=True)

            content = self.renderer.render(tpl, {
                "ContextName": instance.name,
                "contextName": instance.name[0].lower() + instance.name[1:]
            })

            if not self.dry_run:
                self.writer.write(out_path, content)
            generated_files.append(out_path)

        # 2) apply replace_map only to generated files
        for block_id, lines in instance.replace_map.items():
            for f in generated_files:
                scan_and_inject(
                    context_root=f.parent.parent.parent,  # safe root
                    block_id=block_id,
                    lines=lines,
                    dry_run=self.dry_run
                )

        return generated_files
