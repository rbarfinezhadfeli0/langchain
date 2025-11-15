# File Documentation: libs/core/langchain_core/document_loaders/blob_loaders.py

## File Metadata

- **Path**: `libs/core/langchain_core/document_loaders/blob_loaders.py`
- **Filename**: `blob_loaders.py`
- **Extension**: `.py`
- **Size**: 1,079 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/document_loaders/blob_loaders.py`.

## Original Source

```py
"""Schema for Blobs and Blob Loaders.

The goal is to facilitate decoupling of content loading from content parsing code.

In addition, content loading code should provide a lazy loading interface by default.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

# Re-export Blob and PathLike for backwards compatibility
from langchain_core.documents.base import Blob, PathLike

if TYPE_CHECKING:
    from collections.abc import Iterable


class BlobLoader(ABC):
    """Abstract interface for blob loaders implementation.

    Implementer should be able to load raw content from a storage system according
    to some criteria and return the raw content lazily as a stream of blobs.
    """

    @abstractmethod
    def yield_blobs(
        self,
    ) -> Iterable[Blob]:
        """A lazy loader for raw data represented by LangChain's `Blob` object.

        Returns:
            A generator over blobs
        """


# Re-export Blob and Pathlike for backwards compatibility
__all__ = ["Blob", "BlobLoader", "PathLike"]

```

## High-Level Overview

**File**: `libs/core/langchain_core/document_loaders/blob_loaders.py`

This file contains 40 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `abc import ABC, abstractmethod`
- `typing import TYPE_CHECKING`
- `langchain_core.documents.base import Blob, PathLike`

#### Classes

This file defines the following classes:

- `BlobLoader`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/document_loaders/blob_loaders.py](../../../../libs/core/langchain_core/document_loaders/blob_loaders.py)
- **Keyword Index**: [blob_loaders.py_kw.md](./blob_loaders.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

