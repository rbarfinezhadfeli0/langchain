# File Documentation: libs/langchain/langchain_classic/utilities/clickup.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/utilities/clickup.py`
- **Filename**: `clickup.py`
- **Extension**: `.py`
- **Size**: 1,188 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/utilities/clickup.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.utilities.clickup import (
        ClickupAPIWrapper,
        Component,
        CUList,
        Member,
        Space,
        Task,
        Team,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "Component": "langchain_community.utilities.clickup",
    "Task": "langchain_community.utilities.clickup",
    "CUList": "langchain_community.utilities.clickup",
    "Member": "langchain_community.utilities.clickup",
    "Team": "langchain_community.utilities.clickup",
    "Space": "langchain_community.utilities.clickup",
    "ClickupAPIWrapper": "langchain_community.utilities.clickup",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "CUList",
    "ClickupAPIWrapper",
    "Component",
    "Member",
    "Space",
    "Task",
    "Team",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/utilities/clickup.py`

This file contains 46 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING, Any`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/utilities/clickup.py](../../../../libs/langchain/langchain_classic/utilities/clickup.py)
- **Keyword Index**: [clickup.py_kw.md](./clickup.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

