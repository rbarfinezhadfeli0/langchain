# File Documentation: libs/langchain/langchain_classic/callbacks/promptlayer_callback.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/callbacks/promptlayer_callback.py`
- **Filename**: `promptlayer_callback.py`
- **Extension**: `.py`
- **Size**: 734 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/callbacks/promptlayer_callback.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.callbacks.promptlayer_callback import (
        PromptLayerCallbackHandler,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "PromptLayerCallbackHandler": "langchain_community.callbacks.promptlayer_callback",
}

_import_attribute = create_importer(__file__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "PromptLayerCallbackHandler",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/callbacks/promptlayer_callback.py`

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

- **Source**: [libs/langchain/langchain_classic/callbacks/promptlayer_callback.py](../../../../libs/langchain/langchain_classic/callbacks/promptlayer_callback.py)
- **Keyword Index**: [promptlayer_callback.py_kw.md](./promptlayer_callback.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

