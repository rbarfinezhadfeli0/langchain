# Documentation: graph_document.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/graphs/graph_document.py`
- **Type**: .py
- **Size**: 870 bytes
- **Lines**: 34

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.graphs.graph_document import (
        GraphDocument,
        Node,
        Relationship,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "Node": "langchain_community.graphs.graph_document",
    "Relationship": "langchain_community.graphs.graph_document",
    "GraphDocument": "langchain_community.graphs.graph_document",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "GraphDocument",
    "Node",
    "Relationship",
]

```

## Overview

This is a Python source file: `graph_document.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Look up attributes dynamically.

## Detailed Analysis

### Functions

#### `__getattr__(name: str)`
- Returns: `Any`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_graph_document.py` or `libs_langchain_langchain_classic_graphs_graph_document_test.py`
