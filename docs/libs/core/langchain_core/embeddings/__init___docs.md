# Documentation: __init__.py

## File Metadata

- **Path**: `libs/core/langchain_core/embeddings/__init__.py`
- **Type**: .py
- **Size**: 774 bytes
- **Lines**: 32

## Original Source

```py
"""Embeddings."""

from typing import TYPE_CHECKING

from langchain_core._import_utils import import_attr

if TYPE_CHECKING:
    from langchain_core.embeddings.embeddings import Embeddings
    from langchain_core.embeddings.fake import (
        DeterministicFakeEmbedding,
        FakeEmbeddings,
    )

__all__ = ("DeterministicFakeEmbedding", "Embeddings", "FakeEmbeddings")

_dynamic_imports = {
    "Embeddings": "embeddings",
    "DeterministicFakeEmbedding": "fake",
    "FakeEmbeddings": "fake",
}


def __getattr__(attr_name: str) -> object:
    module_name = _dynamic_imports.get(attr_name)
    result = import_attr(attr_name, module_name, __spec__.parent)
    globals()[attr_name] = result
    return result


def __dir__() -> list[str]:
    return list(__all__)

```

## Overview

This is a Python source file: `__init__.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Embeddings.

## Detailed Analysis

### Functions

#### `__getattr__(attr_name: str)`
- Returns: `object`

#### `__dir__()`
- Returns: `list[str]`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_core_langchain_core_embeddings___init___test.py`
