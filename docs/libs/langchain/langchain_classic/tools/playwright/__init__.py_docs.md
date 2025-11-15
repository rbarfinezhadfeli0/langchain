# File Documentation: libs/langchain/langchain_classic/tools/playwright/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/playwright/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 1,291 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/tools/playwright/__init__.py`.

## Original Source

```py
"""Browser tools and toolkit."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import (
        ClickTool,
        CurrentWebPageTool,
        ExtractHyperlinksTool,
        ExtractTextTool,
        GetElementsTool,
        NavigateBackTool,
        NavigateTool,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "NavigateTool": "langchain_community.tools",
    "NavigateBackTool": "langchain_community.tools",
    "ExtractTextTool": "langchain_community.tools",
    "ExtractHyperlinksTool": "langchain_community.tools",
    "GetElementsTool": "langchain_community.tools",
    "ClickTool": "langchain_community.tools",
    "CurrentWebPageTool": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "ClickTool",
    "CurrentWebPageTool",
    "ExtractHyperlinksTool",
    "ExtractTextTool",
    "GetElementsTool",
    "NavigateBackTool",
    "NavigateTool",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/tools/playwright/__init__.py`

This file contains 48 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING, Any`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/tools/playwright/__init__.py](../../../../../libs/langchain/langchain_classic/tools/playwright/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

