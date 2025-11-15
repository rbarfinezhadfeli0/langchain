# Documentation: blob_loaders.py

## File Metadata

- **Path**: `libs/core/langchain_core/document_loaders/blob_loaders.py`
- **Type**: .py
- **Size**: 1079 bytes
- **Lines**: 40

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

## Overview

This is a Python source file: `blob_loaders.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Schema for Blobs and Blob Loaders.

The goal is to facilitate decoupling of content loading from content parsing code.

In addition, content loading code should provide a lazy loading interface by default.

## Detailed Analysis

### Classes

#### `BlobLoader`
- Inherits from: `ABC`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_blob_loaders.py` or `libs_core_langchain_core_document_loaders_blob_loaders_test.py`
