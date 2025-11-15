# File Documentation: libs/langchain/langchain_classic/callbacks/mlflow_callback.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/callbacks/mlflow_callback.py`
- **Filename**: `mlflow_callback.py`
- **Extension**: `.py`
- **Size**: 1,145 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/callbacks/mlflow_callback.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.callbacks.mlflow_callback import (
        MlflowCallbackHandler,
        MlflowLogger,
        analyze_text,
        construct_html_from_prompt_and_generation,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "analyze_text": "langchain_community.callbacks.mlflow_callback",
    "construct_html_from_prompt_and_generation": (
        "langchain_community.callbacks.mlflow_callback"
    ),
    "MlflowLogger": "langchain_community.callbacks.mlflow_callback",
    "MlflowCallbackHandler": "langchain_community.callbacks.mlflow_callback",
}

_import_attribute = create_importer(__file__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "MlflowCallbackHandler",
    "MlflowLogger",
    "analyze_text",
    "construct_html_from_prompt_and_generation",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/callbacks/mlflow_callback.py`

This file contains 39 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/callbacks/mlflow_callback.py](../../../../libs/langchain/langchain_classic/callbacks/mlflow_callback.py)
- **Keyword Index**: [mlflow_callback.py_kw.md](./mlflow_callback.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

