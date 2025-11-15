# File Documentation: libs/langchain/langchain_classic/vectorstores/starrocks.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/vectorstores/starrocks.py`
- **Filename**: `starrocks.py`
- **Extension**: `.py`
- **Size**: 806 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/vectorstores/starrocks.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.vectorstores import StarRocks
    from langchain_community.vectorstores.starrocks import StarRocksSettings

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "StarRocksSettings": "langchain_community.vectorstores.starrocks",
    "StarRocks": "langchain_community.vectorstores",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "StarRocks",
    "StarRocksSettings",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/vectorstores/starrocks.py`

This file contains 29 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/vectorstores/starrocks.py](../../../../libs/langchain/langchain_classic/vectorstores/starrocks.py)
- **Keyword Index**: [starrocks.py_kw.md](./starrocks.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

