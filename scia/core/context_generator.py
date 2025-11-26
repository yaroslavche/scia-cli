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
            "needs_command_service": flags.get("needs_command_service", True),
            "needs_query_service": flags.get("needs_query_service", True),
            "needs_database": flags.get("needs_database", True),
            "needs_ui": flags.get("needs_ui", True)
        }

        files_to_generate = [
            (f"include/domain/aggregate/{name}.hpp",
             "context/include/domain/aggregate/Aggregate.hpp.j2"),
            (f"include/domain/repository/I{name}Repository.hpp",
             "context/include/domain/repository/IRepository.hpp.j2"),
            (f"include/application/composition/{name}Context.hpp",
             "context/include/application/composition/Context.hpp.j2"),
            (f"src/application/composition/{name}Context.cpp", "context/src/application/composition/Context.cpp.j2"),
            ("CMakeLists.txt", "context/CMakeLists.txt.j2"),
        ]

        if context_data["needs_command_service"]:
            command_feature_files_to_generate = [
                (f"include/application/command/Create{name}Command.hpp",
                 "context/include/application/command/CreateCommand.hpp.j2"),
                (f"include/application/command/Delete{name}Command.hpp",
                 "context/include/application/command/DeleteCommand.hpp.j2"),
                (f"include/application/port/I{name}CommandService.hpp",
                 "context/include/application/port/ICommandService.hpp.j2"),
                (f"include/application/{name}CommandService.hpp",
                 "context/include/application/CommandService.hpp.j2"),
                (f"src/application/{name}CommandService.cpp",
                 "context/src/application/CommandService.cpp.j2"),
            ]
            files_to_generate += command_feature_files_to_generate

        if context_data["needs_query_service"]:
            query_feature_files_to_generate = [
                (f"include/application/dto/{name}Dto.hpp",
                 "context/include/application/dto/Dto.hpp.j2"),
                (f"include/application/port/I{name}QueryService.hpp",
                 "context/include/application/port/IQueryService.hpp.j2"),
                (f"include/application/query/FindAll{name}Query.hpp",
                 "context/include/application/query/FindAllQuery.hpp.j2"),
                (f"include/application/query/FindById{name}Query.hpp",
                 "context/include/application/query/FindByIdQuery.hpp.j2"),
                (f"include/application/{name}QueryService.hpp",
                 "context/include/application/QueryService.hpp.j2"),
                (f"src/application/{name}QueryService.cpp",
                 "context/src/application/QueryService.cpp.j2"),
            ]
            files_to_generate += query_feature_files_to_generate

        if context_data["needs_database"]:
            database_feature_files_to_generate = [
                (f"include/infrastructure/sqlite/{name}Mapper.hpp",
                 "context/include/infrastructure/sqlite/Mapper.hpp.j2"),
                (f"include/infrastructure/sqlite/{name}SqliteRepository.hpp",
                 "context/include/infrastructure/sqlite/SqliteRepository.hpp.j2"),
                (f"src/infrastructure/sqlite/{name}SqliteRepository.cpp",
                 "context/src/infrastructure/sqlite/SqliteRepository.cpp.j2"),
            ]
            files_to_generate += database_feature_files_to_generate

        if context_data["needs_ui"]:
            ui_feature_files_to_generate = [
                (f"include/ui/viewmodel/Qml{name}View.hpp",
                 "context/include/ui/viewmodel/QmlView.hpp.j2"),
                (f"include/ui/viewmodel/{name}ViewModel.hpp",
                 "context/include/ui/viewmodel/ViewModel.hpp.j2"),
                (f"src/ui/viewmodel/Qml{name}View.cpp",
                 "context/src/ui/viewmodel/QmlView.cpp.j2"),
                (f"src/ui/viewmodel/{name}ViewModel.cpp",
                 "context/src/ui/viewmodel/ViewModel.cpp.j2"),
            ]
            files_to_generate += ui_feature_files_to_generate

        success = True
        for output_rel_path, template_name in files_to_generate:
            output_path = self.output_path_prefix / context_data["ContextName"] / output_rel_path
            output_dir = output_path.parent
            output_dir.mkdir(parents=True, exist_ok=True)
            try:
                # todo: add wire id queue and inject replace text in this method
                content = self.renderer.render(template_name, context_data)
                if not self.dry_run:
                    self.writer.write(output_path, content, self.dry_run)
            except Exception as e:
                success = False
        return success
