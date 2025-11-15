# File Documentation: libs/langchain/langchain_classic/tools/openapi/utils/openapi_utils.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/openapi/utils/openapi_utils.py`
- **Filename**: `openapi_utils.py`
- **Extension**: `.py`
- **Size**: 842 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/tools/openapi/utils/openapi_utils.py`.

## Original Source

```py
"""Utility functions for parsing an OpenAPI spec. Kept for backwards compat."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools import OpenAPISpec
    from langchain_community.utilities.openapi import HTTPVerb

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "HTTPVerb": "langchain_community.utilities.openapi",
    "OpenAPISpec": "langchain_community.tools",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "HTTPVerb",
    "OpenAPISpec",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/tools/openapi/utils/openapi_utils.py`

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

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/tools/openapi/utils/openapi_utils.py](../../../../../../libs/langchain/langchain_classic/tools/openapi/utils/openapi_utils.py)
- **Keyword Index**: [openapi_utils.py_kw.md](./openapi_utils.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

