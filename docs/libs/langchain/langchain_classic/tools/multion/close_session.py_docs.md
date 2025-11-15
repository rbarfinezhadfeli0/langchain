# File Documentation: libs/langchain/langchain_classic/tools/multion/close_session.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/multion/close_session.py`
- **Filename**: `close_session.py`
- **Extension**: `.py`
- **Size**: 841 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/tools/multion/close_session.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.tools.multion.close_session import (
        CloseSessionSchema,
        MultionCloseSession,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "CloseSessionSchema": "langchain_community.tools.multion.close_session",
    "MultionCloseSession": "langchain_community.tools.multion.close_session",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "CloseSessionSchema",
    "MultionCloseSession",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/tools/multion/close_session.py`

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

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/tools/multion/close_session.py](../../../../../libs/langchain/langchain_classic/tools/multion/close_session.py)
- **Keyword Index**: [close_session.py_kw.md](./close_session.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

