# Keywords: libs/cli/langchain_cli/utils/git.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/cli/langchain_cli/utils/git.py`.

---

### Classs

#### `DependencySource`

- **Type**: class
- **Description**: Dependency source information.
- **Line**: 26
- **Reference**: [libs/cli/langchain_cli/utils/git.py:26](../libs/cli/langchain_cli/utils/git_docs.md)
- **Methods**: 

### Functions

#### `_get_repo_path`

- **Type**: function
- **Description**: Function: _get_repo_path
- **Line**: 198
- **Reference**: [libs/cli/langchain_cli/utils/git.py:198](../libs/cli/langchain_cli/utils/git_docs.md)
- **Arguments**: `gitstring`, `ref`, `repo_dir`

#### `_list_arg_to_length`

- **Type**: function
- **Description**: Function: _list_arg_to_length
- **Line**: 132
- **Reference**: [libs/cli/langchain_cli/utils/git.py:132](../libs/cli/langchain_cli/utils/git_docs.md)
- **Arguments**: `arg`, `num`

#### `copy_repo`

- **Type**: function
- **Description**: Copiy a repo, ignoring git folders.

Raises `FileNotFound` if it can't find source
- **Line**: 243
- **Reference**: [libs/cli/langchain_cli/utils/git.py:243](../libs/cli/langchain_cli/utils/git_docs.md)
- **Arguments**: `source`, `destination`

#### `ignore_func`

- **Type**: function
- **Description**: Function: ignore_func
- **Line**: 252
- **Reference**: [libs/cli/langchain_cli/utils/git.py:252](../libs/cli/langchain_cli/utils/git_docs.md)
- **Arguments**: `_`, `files`

#### `parse_dependencies`

- **Type**: function
- **Description**: Parse dependencies.

Args:
    dependencies: The dependencies to parse
    repo: The repositories to use
    branch: the branches to use
    api_path: the api paths to use

Returns:
    A list of Depe
- **Line**: 143
- **Reference**: [libs/cli/langchain_cli/utils/git.py:143](../libs/cli/langchain_cli/utils/git_docs.md)
- **Arguments**: `dependencies`, `repo`, `branch`, `api_path`

#### `parse_dependency_string`

- **Type**: function
- **Description**: Parse a dependency string into a `DependencySource`.

Args:
    dep: The dependency string
    repo: Optional repository
    branch: Optional branch
    api_path: Optional API path

Returns:
    The p
- **Line**: 37
- **Reference**: [libs/cli/langchain_cli/utils/git.py:37](../libs/cli/langchain_cli/utils/git_docs.md)
- **Arguments**: `dep`, `repo`, `branch`, `api_path`

#### `update_repo`

- **Type**: function
- **Description**: Update a git repository to the specified ref.

Tries to pull if the repo already exists, otherwise clones it.

Args:
    gitstring: The git repository URL.
    ref: The git reference.
    repo_dir: Th
- **Line**: 212
- **Reference**: [libs/cli/langchain_cli/utils/git.py:212](../libs/cli/langchain_cli/utils/git_docs.md)
- **Arguments**: `gitstring`, `ref`, `repo_dir`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `git.Repo`

- **Type**: import
- **Description**: Imported module or function: git.Repo

#### `hashlib`

- **Type**: import
- **Description**: Imported module or function: hashlib

#### `langchain_cli.constants.DEFAULT_GIT_REF`

- **Type**: import
- **Description**: Imported module or function: langchain_cli.constants.DEFAULT_GIT_REF

#### `langchain_cli.constants.DEFAULT_GIT_REPO`

- **Type**: import
- **Description**: Imported module or function: langchain_cli.constants.DEFAULT_GIT_REPO

#### `langchain_cli.constants.DEFAULT_GIT_SUBDIRECTORY`

- **Type**: import
- **Description**: Imported module or function: langchain_cli.constants.DEFAULT_GIT_SUBDIRECTORY

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `shutil`

- **Type**: import
- **Description**: Imported module or function: shutil

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing.TypedDict`

- **Type**: import
- **Description**: Imported module or function: typing.TypedDict

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Argument`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Copiy`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Dependency`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `FileNotFound`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Repo`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Tries`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `Update`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `active_branch`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `again`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `api_path`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `api_paths`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `base_subdir`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `branch`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `branches`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `clone`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `clone_from`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `cloned`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `clones`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `constants`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `copytree`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `defined`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py

#### `delete`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/langchain_cli/utils/git.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
