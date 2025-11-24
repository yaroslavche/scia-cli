WIRE_FEATURES = {
    "command": {
        "includes": ["application/{ContextName}CommandService.hpp"],
        "constructor_code": ["// register CommandService for {ContextName}"]
    },
    "query": {
        "includes": ["application/{ContextName}QueryService.hpp"],
        "constructor_code": ["// register QueryService for {ContextName}"]
    },
    "repository": {
        "includes": ["domain/repository/I{ContextName}Repository.hpp"],
        "constructor_code": ["// register Repository for {ContextName}"]
    },
    "viewmodel": {
        "includes": [
            "ui/viewmodel/{ContextName}ViewModel.hpp",
            "ui/viewmodel/Qml{ContextName}.hpp"
        ],
        "constructor_code": ["// register ViewModel and QML registry for {ContextName}"]
    },
    "database": {
        "includes": ["infrastructure/sqlite/Sqlite{ContextName}Repository.hpp"],
        "constructor_code": ["// register DB Repository for {ContextName}"]
    }
}
