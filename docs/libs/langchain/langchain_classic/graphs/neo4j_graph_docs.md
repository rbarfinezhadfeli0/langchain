# Documentation: neo4j_graph.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/graphs/neo4j_graph.py`
- **Type**: .py
- **Size**: 617 bytes
- **Lines**: 24

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.graphs import Neo4jGraph

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {"Neo4jGraph": "langchain_community.graphs"}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "Neo4jGraph",
]

```

## Overview

This is a Python source file: `neo4j_graph.py`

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

Look for tests in `tests/` directories matching `test_neo4j_graph.py` or `libs_langchain_langchain_classic_graphs_neo4j_graph_test.py`
