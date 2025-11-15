# File Documentation: libs/langchain/langchain_classic/utilities/vertexai.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/utilities/vertexai.py`
- **Filename**: `vertexai.py`
- **Extension**: `.py`
- **Size**: 1,064 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/utilities/vertexai.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.utilities.vertexai import (
        create_retry_decorator,
        get_client_info,
        init_vertexai,
        raise_vertex_import_error,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "create_retry_decorator": "langchain_community.utilities.vertexai",
    "raise_vertex_import_error": "langchain_community.utilities.vertexai",
    "init_vertexai": "langchain_community.utilities.vertexai",
    "get_client_info": "langchain_community.utilities.vertexai",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "create_retry_decorator",
    "get_client_info",
    "init_vertexai",
    "raise_vertex_import_error",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/utilities/vertexai.py`

This file contains 37 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/utilities/vertexai.py](../../../../libs/langchain/langchain_classic/utilities/vertexai.py)
- **Keyword Index**: [vertexai.py_kw.md](./vertexai.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

