# File Documentation: libs/core/langchain_core/document_loaders/__init__.py

## File Metadata

- **Path**: `libs/core/langchain_core/document_loaders/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 975 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/document_loaders/__init__.py`.

## Original Source

```py
"""Document loaders."""

from typing import TYPE_CHECKING

from langchain_core._import_utils import import_attr

if TYPE_CHECKING:
    from langchain_core.document_loaders.base import BaseBlobParser, BaseLoader
    from langchain_core.document_loaders.blob_loaders import Blob, BlobLoader, PathLike
    from langchain_core.document_loaders.langsmith import LangSmithLoader

__all__ = (
    "BaseBlobParser",
    "BaseLoader",
    "Blob",
    "BlobLoader",
    "LangSmithLoader",
    "PathLike",
)

_dynamic_imports = {
    "BaseBlobParser": "base",
    "BaseLoader": "base",
    "Blob": "blob_loaders",
    "BlobLoader": "blob_loaders",
    "PathLike": "blob_loaders",
    "LangSmithLoader": "langsmith",
}


def __getattr__(attr_name: str) -> object:
    module_name = _dynamic_imports.get(attr_name)
    result = import_attr(attr_name, module_name, __spec__.parent)
    globals()[attr_name] = result
    return result


def __dir__() -> list[str]:
    return list(__all__)

```

## High-Level Overview

**File**: `libs/core/langchain_core/document_loaders/__init__.py`

This file contains 40 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING`
- `langchain_core._import_utils import import_attr`

#### Functions

This file defines the following functions:

- `__getattr__(attr_name: str)`
- `__dir__()`

## Related Files

- **Source**: [libs/core/langchain_core/document_loaders/__init__.py](../../../../libs/core/langchain_core/document_loaders/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

