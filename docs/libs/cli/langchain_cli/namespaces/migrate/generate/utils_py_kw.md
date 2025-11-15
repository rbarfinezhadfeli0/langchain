# Keywords: libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/cli/langchain_cli/namespaces/migrate/generate/utils.py`.

---

### Classs

#### `ClassVisitor`

- **Type**: class
- **Description**: Class definition: ClassVisitor
- **Line**: 48
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:48](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Methods**: `visit_ClassDef`

#### `ImportExtractor`

- **Type**: class
- **Description**: Import extractor.
- **Line**: 21
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:21](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Methods**: `__init__`, `visit_ImportFrom`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Extract all imports from the given code, optionally filtering by package.
- **Line**: 24
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:24](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `self`

#### `_get_all_classnames_from_file`

- **Type**: function
- **Description**: Extract all class names from a file.
- **Line**: 95
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:95](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `file`, `pkg`

#### `_get_class_names`

- **Type**: function
- **Description**: Extract class names from a code string.
- **Line**: 39
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:39](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `code`

#### `_get_current_module`

- **Type**: function
- **Description**: Convert a path to a module name.
- **Line**: 213
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:213](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `path`, `pkg_root`

#### `find_imports_from_package`

- **Type**: function
- **Description**: Find imports in code.

Args:
    code: The code to analyze.
    from_package: If provided, only return imports from this package.

Returns:
    A list of tuples `(module, name)` representing the impor
- **Line**: 190
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:190](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `code`

#### `find_subclasses_in_module`

- **Type**: function
- **Description**: Find all classes in the module that inherit from one of the classes.

Args:
    module: The module to inspect.
    classes_: A list of classes to check against.

Returns:
    A list of class names tha
- **Line**: 77
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:77](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `module`, `classes_`

#### `identify_all_imports_in_file`

- **Type**: function
- **Description**: Identify all the imports in the given file.

Args:
    file: The file to analyze.
    from_package: If provided, only return imports from this package.

Returns:
    A list of tuples `(module, name)` 
- **Line**: 104
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:104](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `file`

#### `identify_pkg_source`

- **Type**: function
- **Description**: Identify the source of the package.

Args:
    pkg_root: the root of the package. This contains source + tests, and other
        things like pyproject.toml, lock files etc

Returns:
    Returns the p
- **Line**: 122
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:122](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `pkg_root`

#### `is_subclass`

- **Type**: function
- **Description**: Check if the given class object is a subclass of any class in list classes.

Args:
    class_obj: The class to check.
    classes_: A list of classes to check against.

Returns:
    True if `class_obj
- **Line**: 60
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:60](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `class_obj`, `classes_`

#### `list_classes_by_package`

- **Type**: function
- **Description**: List all classes in a package.

Args:
    pkg_root: the root of the package.

Returns:
    A list of tuples `(module, class_name)` representing all classes found in the
    package, excluding test fil
- **Line**: 144
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:144](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `pkg_root`

#### `list_init_imports_by_package`

- **Type**: function
- **Description**: List all the things that are being imported in a package by module.

Args:
    pkg_root: the root of the package.

Returns:
    A list of tuples `(module, name)` representing the imports found in
    
- **Line**: 166
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:166](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `pkg_root`

#### `visit_ClassDef`

- **Type**: function
- **Description**: Function: visit_ClassDef
- **Line**: 50
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:50](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `self`, `node`

#### `visit_ImportFrom`

- **Type**: function
- **Description**: Function: visit_ImportFrom
- **Line**: 30
- **Reference**: [libs/cli/langchain_cli/namespaces/migrate/generate/utils.py:30](../libs/cli/langchain_cli/namespaces/migrate/generate/utils_docs.md)
- **Arguments**: `self`, `node`

### Imports

#### `ast`

- **Type**: import
- **Description**: Imported module or function: ast

#### `inspect`

- **Type**: import
- **Description**: Imported module or function: inspect

#### `os`

- **Type**: import
- **Description**: Imported module or function: os

#### `pathlib`

- **Type**: import
- **Description**: Imported module or function: pathlib

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `types.ModuleType`

- **Type**: import
- **Description**: Imported module or function: types.ModuleType

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `ClassDef`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Define`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `HERE`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Identify`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Import`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `ImportFrom`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Iterate`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `ModuleType`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `NodeVisitor`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Scan`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `Strip`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `There`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `__file__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `_name`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `against`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `alias`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `analyze`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `as_posix`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `being`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `bring`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `class_name`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `class_names`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `class_obj`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `classes`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py

#### `classes_`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/namespaces/migrate/generate/utils.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
