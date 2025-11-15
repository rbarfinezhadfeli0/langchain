# Documentation: networkx_graph.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/graphs/networkx_graph.py`
- **Type**: .py
- **Size**: 1050 bytes
- **Lines**: 37

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.graphs import NetworkxEntityGraph
    from langchain_community.graphs.networkx_graph import (
        KnowledgeTriple,
        get_entities,
        parse_triples,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "KnowledgeTriple": "langchain_community.graphs.networkx_graph",
    "parse_triples": "langchain_community.graphs.networkx_graph",
    "get_entities": "langchain_community.graphs.networkx_graph",
    "NetworkxEntityGraph": "langchain_community.graphs",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "KnowledgeTriple",
    "NetworkxEntityGraph",
    "get_entities",
    "parse_triples",
]

```

## Overview

This is a Python source file: `networkx_graph.py`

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

Look for tests in `tests/` directories matching `test_networkx_graph.py` or `libs_langchain_langchain_classic_graphs_networkx_graph_test.py`
