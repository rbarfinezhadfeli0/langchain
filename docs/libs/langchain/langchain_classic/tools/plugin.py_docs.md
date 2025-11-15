# File Documentation: libs/langchain/langchain_classic/tools/plugin.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/plugin.py`
- **Filename**: `plugin.py`
- **Extension**: `.py`
- **Size**: 943 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/tools/plugin.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import AIPluginTool
    from langchain_community.tools.plugin import AIPlugin, AIPluginToolSchema, ApiConfig

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "ApiConfig": "langchain_community.tools.plugin",
    "AIPlugin": "langchain_community.tools.plugin",
    "AIPluginToolSchema": "langchain_community.tools.plugin",
    "AIPluginTool": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AIPlugin",
    "AIPluginTool",
    "AIPluginToolSchema",
    "ApiConfig",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/tools/plugin.py`

This file contains 33 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/tools/plugin.py](../../../../libs/langchain/langchain_classic/tools/plugin.py)
- **Keyword Index**: [plugin.py_kw.md](./plugin.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

