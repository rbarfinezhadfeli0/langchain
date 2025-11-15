# File Documentation: libs/langchain/langchain_classic/tools/bearly/tool.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/bearly/tool.py`
- **Filename**: `tool.py`
- **Extension**: `.py`
- **Size**: 965 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/tools/bearly/tool.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import BearlyInterpreterTool
    from langchain_community.tools.bearly.tool import (
        BearlyInterpreterToolArguments,
        FileInfo,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "BearlyInterpreterToolArguments": "langchain_community.tools.bearly.tool",
    "FileInfo": "langchain_community.tools.bearly.tool",
    "BearlyInterpreterTool": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "BearlyInterpreterTool",
    "BearlyInterpreterToolArguments",
    "FileInfo",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/tools/bearly/tool.py`

This file contains 34 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/tools/bearly/tool.py](../../../../../libs/langchain/langchain_classic/tools/bearly/tool.py)
- **Keyword Index**: [tool.py_kw.md](./tool.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

