from scia.core.model.context_instance import ContextInstance


class ContextGenerator:
    def __init__(self, project_root, registry, templates_path=None, output_path_prefix=None):
        self.project_root = project_root
        self.registry = registry
        self.templates_path = templates_path
        self.output_path_prefix = output_path_prefix or project_root

    def build_instance(self, name: str, flags: dict) -> ContextInstance:
        replace_map = {}
        root = self.output_path_prefix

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

        if flags["needs_command_service"]:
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

        if flags["needs_query_service"]:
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

        if flags["needs_database"]:
            database_feature_files_to_generate = [
                (f"include/infrastructure/sqlite/{name}Mapper.hpp",
                 "context/include/infrastructure/sqlite/Mapper.hpp.j2"),
                (f"include/infrastructure/sqlite/{name}SqliteRepository.hpp",
                 "context/include/infrastructure/sqlite/SqliteRepository.hpp.j2"),
                (f"src/infrastructure/sqlite/{name}SqliteRepository.cpp",
                 "context/src/infrastructure/sqlite/SqliteRepository.cpp.j2"),
            ]
            files_to_generate += database_feature_files_to_generate

        if flags["needs_ui"]:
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

        replace_map["includes"] = [
            f"#include <application/{name}CommandService.hpp>"
        ]

        replace_map["register-services"] = [
            f"services.registerService<{name}CommandService>();"
        ]

        return ContextInstance(
            name=name,
            root=root,
            files_to_generate=files_to_generate,
            replace_map=replace_map
        )
