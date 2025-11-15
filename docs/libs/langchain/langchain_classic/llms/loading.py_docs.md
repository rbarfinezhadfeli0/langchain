# File Documentation: libs/langchain/langchain_classic/llms/loading.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/llms/loading.py`
- **Filename**: `loading.py`
- **Extension**: `.py`
- **Size**: 744 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/llms/loading.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.llms.loading import load_llm, load_llm_from_config

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "load_llm_from_config": "langchain_community.llms.loading",
    "load_llm": "langchain_community.llms.loading",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "load_llm",
    "load_llm_from_config",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/llms/loading.py`

This file contains 28 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/llms/loading.py](../../../../libs/langchain/langchain_classic/llms/loading.py)
- **Keyword Index**: [loading.py_kw.md](./loading.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

