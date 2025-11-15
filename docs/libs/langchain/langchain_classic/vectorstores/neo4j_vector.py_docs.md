# File Documentation: libs/langchain/langchain_classic/vectorstores/neo4j_vector.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/vectorstores/neo4j_vector.py`
- **Filename**: `neo4j_vector.py`
- **Extension**: `.py`
- **Size**: 797 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/vectorstores/neo4j_vector.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.vectorstores import Neo4jVector
    from langchain_community.vectorstores.neo4j_vector import SearchType

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "SearchType": "langchain_community.vectorstores.neo4j_vector",
    "Neo4jVector": "langchain_community.vectorstores",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "Neo4jVector",
    "SearchType",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/vectorstores/neo4j_vector.py`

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

- **Source**: [libs/langchain/langchain_classic/vectorstores/neo4j_vector.py](../../../../libs/langchain/langchain_classic/vectorstores/neo4j_vector.py)
- **Keyword Index**: [neo4j_vector.py_kw.md](./neo4j_vector.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

