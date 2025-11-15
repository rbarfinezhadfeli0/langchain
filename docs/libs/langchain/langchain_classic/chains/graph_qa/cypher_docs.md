# Documentation: cypher.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/graph_qa/cypher.py`
- **Type**: .py
- **Size**: 1213 bytes
- **Lines**: 40

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chains.graph_qa.cypher import (
        CYPHER_GENERATION_PROMPT,
        INTERMEDIATE_STEPS_KEY,
        GraphCypherQAChain,
        construct_schema,
        extract_cypher,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "GraphCypherQAChain": "langchain_community.chains.graph_qa.cypher",
    "INTERMEDIATE_STEPS_KEY": "langchain_community.chains.graph_qa.cypher",
    "construct_schema": "langchain_community.chains.graph_qa.cypher",
    "extract_cypher": "langchain_community.chains.graph_qa.cypher",
    "CYPHER_GENERATION_PROMPT": "langchain_community.chains.graph_qa.cypher",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "CYPHER_GENERATION_PROMPT",
    "INTERMEDIATE_STEPS_KEY",
    "GraphCypherQAChain",
    "construct_schema",
    "extract_cypher",
]

```

## Overview

This is a Python source file: `cypher.py`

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

Look for tests in `tests/` directories matching `test_cypher.py` or `libs_langchain_langchain_classic_chains_graph_qa_cypher_test.py`
