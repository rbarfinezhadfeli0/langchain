# File Documentation: libs/langchain/langchain_classic/tools/tavily_search/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/tavily_search/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 848 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/tools/tavily_search/__init__.py`.

## Original Source

```py
"""Tavily Search API toolkit."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools.tavily_search.tool import (
        TavilyAnswer,
        TavilySearchResults,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "TavilySearchResults": "langchain_community.tools.tavily_search.tool",
    "TavilyAnswer": "langchain_community.tools.tavily_search.tool",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "TavilyAnswer",
    "TavilySearchResults",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/tools/tavily_search/__init__.py`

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

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/tools/tavily_search/__init__.py](../../../../../libs/langchain/langchain_classic/tools/tavily_search/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

