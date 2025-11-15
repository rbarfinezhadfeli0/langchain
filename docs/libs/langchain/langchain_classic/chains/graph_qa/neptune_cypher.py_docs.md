# File Documentation: libs/langchain/langchain_classic/chains/graph_qa/neptune_cypher.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/graph_qa/neptune_cypher.py`
- **Filename**: `neptune_cypher.py`
- **Extension**: `.py`
- **Size**: 1,240 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/graph_qa/neptune_cypher.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chains.graph_qa.neptune_cypher import (
        INTERMEDIATE_STEPS_KEY,
        NeptuneOpenCypherQAChain,
        extract_cypher,
        trim_query,
        use_simple_prompt,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "INTERMEDIATE_STEPS_KEY": "langchain_community.chains.graph_qa.neptune_cypher",
    "NeptuneOpenCypherQAChain": "langchain_community.chains.graph_qa.neptune_cypher",
    "extract_cypher": "langchain_community.chains.graph_qa.neptune_cypher",
    "trim_query": "langchain_community.chains.graph_qa.neptune_cypher",
    "use_simple_prompt": "langchain_community.chains.graph_qa.neptune_cypher",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "INTERMEDIATE_STEPS_KEY",
    "NeptuneOpenCypherQAChain",
    "extract_cypher",
    "trim_query",
    "use_simple_prompt",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/graph_qa/neptune_cypher.py`

This file contains 40 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/chains/graph_qa/neptune_cypher.py](../../../../../libs/langchain/langchain_classic/chains/graph_qa/neptune_cypher.py)
- **Keyword Index**: [neptune_cypher.py_kw.md](./neptune_cypher.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

