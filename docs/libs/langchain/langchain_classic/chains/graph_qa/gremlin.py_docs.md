# File Documentation: libs/langchain/langchain_classic/chains/graph_qa/gremlin.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/graph_qa/gremlin.py`
- **Filename**: `gremlin.py`
- **Extension**: `.py`
- **Size**: 1,098 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/graph_qa/gremlin.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chains.graph_qa.gremlin import (
        GRAPHDB_SPARQL_FIX_TEMPLATE,
        INTERMEDIATE_STEPS_KEY,
        GremlinQAChain,
        extract_gremlin,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "GRAPHDB_SPARQL_FIX_TEMPLATE": "langchain_community.chains.graph_qa.gremlin",
    "GremlinQAChain": "langchain_community.chains.graph_qa.gremlin",
    "INTERMEDIATE_STEPS_KEY": "langchain_community.chains.graph_qa.gremlin",
    "extract_gremlin": "langchain_community.chains.graph_qa.gremlin",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "GRAPHDB_SPARQL_FIX_TEMPLATE",
    "INTERMEDIATE_STEPS_KEY",
    "GremlinQAChain",
    "extract_gremlin",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/graph_qa/gremlin.py`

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

- **Source**: [libs/langchain/langchain_classic/chains/graph_qa/gremlin.py](../../../../../libs/langchain/langchain_classic/chains/graph_qa/gremlin.py)
- **Keyword Index**: [gremlin.py_kw.md](./gremlin.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

