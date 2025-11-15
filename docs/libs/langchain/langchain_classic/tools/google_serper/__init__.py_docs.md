# File Documentation: libs/langchain/langchain_classic/tools/google_serper/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/google_serper/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 823 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/tools/google_serper/__init__.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import GoogleSerperResults, GoogleSerperRun

"""Google Serper API Toolkit."""
"""Tool for the Serer.dev Google Search API."""

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "GoogleSerperRun": "langchain_community.tools",
    "GoogleSerperResults": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "GoogleSerperResults",
    "GoogleSerperRun",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/tools/google_serper/__init__.py`

This file contains 31 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING, Any`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/tools/google_serper/__init__.py](../../../../../libs/langchain/langchain_classic/tools/google_serper/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

