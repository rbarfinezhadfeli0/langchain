# File Documentation: libs/langchain/langchain_classic/chains/graph_qa/neptune_sparql.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/graph_qa/neptune_sparql.py`
- **Filename**: `neptune_sparql.py`
- **Extension**: `.py`
- **Size**: 1,145 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/graph_qa/neptune_sparql.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chains.graph_qa.neptune_sparql import (
        INTERMEDIATE_STEPS_KEY,
        SPARQL_GENERATION_TEMPLATE,
        NeptuneSparqlQAChain,
        extract_sparql,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "INTERMEDIATE_STEPS_KEY": "langchain_community.chains.graph_qa.neptune_sparql",
    "NeptuneSparqlQAChain": "langchain_community.chains.graph_qa.neptune_sparql",
    "SPARQL_GENERATION_TEMPLATE": "langchain_community.chains.graph_qa.neptune_sparql",
    "extract_sparql": "langchain_community.chains.graph_qa.neptune_sparql",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "INTERMEDIATE_STEPS_KEY",
    "SPARQL_GENERATION_TEMPLATE",
    "NeptuneSparqlQAChain",
    "extract_sparql",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/graph_qa/neptune_sparql.py`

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

- **Source**: [libs/langchain/langchain_classic/chains/graph_qa/neptune_sparql.py](../../../../../libs/langchain/langchain_classic/chains/graph_qa/neptune_sparql.py)
- **Keyword Index**: [neptune_sparql.py_kw.md](./neptune_sparql.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

