# File Documentation: libs/cli/langchain_cli/utils/pyproject.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/utils/pyproject.py`
- **Filename**: `pyproject.py`
- **Extension**: `.py`
- **Size**: 1,680 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/utils/pyproject.py`.

## Original Source

```py
"""Pyproject.toml utilities."""

import contextlib
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from tomlkit import dump, inline_table, load
from tomlkit.items import InlineTable


def _get_dep_inline_table(path: Path) -> InlineTable:
    dep = inline_table()
    dep.update({"path": str(path), "develop": True})
    return dep


def add_dependencies_to_pyproject_toml(
    pyproject_toml: Path,
    local_editable_dependencies: Iterable[tuple[str, Path]],
) -> None:
    """Add dependencies to `pyproject.toml`."""
    with pyproject_toml.open(encoding="utf-8") as f:
        # tomlkit types aren't amazing - treat as Dict instead
        pyproject: dict[str, Any] = load(f)
        pyproject["tool"]["poetry"]["dependencies"].update(
            {
                name: _get_dep_inline_table(loc.relative_to(pyproject_toml.parent))
                for name, loc in local_editable_dependencies
            },
        )
    with pyproject_toml.open("w", encoding="utf-8") as f:
        dump(pyproject, f)


def remove_dependencies_from_pyproject_toml(
    pyproject_toml: Path,
    local_editable_dependencies: Iterable[str],
) -> None:
    """Remove dependencies from `pyproject.toml`."""
    with pyproject_toml.open(encoding="utf-8") as f:
        pyproject: dict[str, Any] = load(f)
        # tomlkit types aren't amazing - treat as Dict instead
        dependencies = pyproject["tool"]["poetry"]["dependencies"]
        for name in local_editable_dependencies:
            with contextlib.suppress(KeyError):
                del dependencies[name]

    with pyproject_toml.open("w", encoding="utf-8") as f:
        dump(pyproject, f)

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/utils/pyproject.py`

This file contains 51 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `contextlib`
- `collections.abc import Iterable`
- `pathlib import Path`
- `typing import Any`
- `tomlkit import dump, inline_table, load`
- `tomlkit.items import InlineTable`

#### Functions

This file defines the following functions:

- `_get_dep_inline_table(path: Path)`
- `add_dependencies_to_pyproject_toml(
    pyproject_toml: Path,
    local_editable_dependencies: Iterable[tuple[str, Path]],
)`
- `remove_dependencies_from_pyproject_toml(
    pyproject_toml: Path,
    local_editable_dependencies: Iterable[str],
)`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/cli/langchain_cli/utils/pyproject.py](../../../../libs/cli/langchain_cli/utils/pyproject.py)
- **Keyword Index**: [pyproject.py_kw.md](./pyproject.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

