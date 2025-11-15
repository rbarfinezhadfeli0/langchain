# Keywords: libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/cli/langchain_cli/namespaces/migrate/generate/generic.py`.

---

### Functions

#### `generate_raw_migrations`

- **Type**: function
- **Description**: Scan the `langchain` package and generate migrations for all modules.

Args:
    from_package: The package to migrate from.
    to_package: The package to migrate to.
    filter_by_all: Whether to onl
- **Line**: 9
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/generic.py:9](../libs/cli/langchain_cli/namespaces/migrate/generate/generic_docs.md)
- **Arguments**: `from_package`, `to_package`, `filter_by_all`

#### `generate_simplified_migrations`

- **Type**: function
- **Description**: Get all the raw migrations, then simplify them if possible.

Args:
    from_package: The package to migrate from.
    to_package: The package to migrate to.
    filter_by_all: Whether to only consider
- **Line**: 143
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/generic.py:143](../libs/cli/langchain_cli/namespaces/migrate/generate/generic_docs.md)
- **Arguments**: `from_package`, `to_package`, `filter_by_all`

#### `generate_top_level_imports`

- **Type**: function
- **Description**: Look at all the top level modules in langchain_community.

Attempt to import everything from each `__init__` file. For example,

langchain_community/
    chat_models/
        __init__.py # <-- import 
- **Line**: 75
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/generic.py:75](../libs/cli/langchain_cli/namespaces/migrate/generate/generic_docs.md)
- **Arguments**: `pkg`

#### `handle_module`

- **Type**: function
- **Description**: Function: handle_module
- **Line**: 108
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/generic.py:108](../libs/cli/langchain_cli/namespaces/migrate/generate/generic_docs.md)
- **Arguments**: `module`, `module_name`

### Imports

#### `importlib`

- **Type**: import
- **Description**: Imported module or function: importlib

#### `inspect`

- **Type**: import
- **Description**: Imported module or function: inspect

#### `pkgutil`

- **Type**: import
- **Description**: Imported module or function: pkgutil

#### `types.ModuleType`

- **Type**: import
- **Description**: Imported module or function: types.ModuleType

### Identifiers

#### `Append`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Capture`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Form`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Iterate`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Look`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `ModuleNotFoundError`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `ModuleType`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Scan`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `__init__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `__module__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `__path__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `_finder`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `_importer`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `_ispkg`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `all_objects`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `chat_models`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `classes`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `collect`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `community`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `consider`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `contain`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `continue`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `core`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `declared`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `deduped_migrations`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `deduplicate`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py

#### `defined`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/generic.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
