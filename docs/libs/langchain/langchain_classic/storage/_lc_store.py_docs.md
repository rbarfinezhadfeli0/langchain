# File Documentation: libs/langchain/langchain_classic/storage/_lc_store.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/storage/_lc_store.py`
- **Filename**: `_lc_store.py`
- **Extension**: `.py`
- **Size**: 2,604 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/storage/_lc_store.py`.

## Original Source

```py
"""Create a key-value store for any langchain serializable object."""

from collections.abc import Callable
from typing import Any

from langchain_core.documents import Document
from langchain_core.load import Serializable, dumps, loads
from langchain_core.stores import BaseStore, ByteStore

from langchain_classic.storage.encoder_backed import EncoderBackedStore


def _dump_as_bytes(obj: Serializable) -> bytes:
    """Return a bytes representation of a `Document`."""
    return dumps(obj).encode("utf-8")


def _dump_document_as_bytes(obj: Any) -> bytes:
    """Return a bytes representation of a `Document`."""
    if not isinstance(obj, Document):
        msg = "Expected a Document instance"
        raise TypeError(msg)
    return dumps(obj).encode("utf-8")


def _load_document_from_bytes(serialized: bytes) -> Document:
    """Return a document from a bytes representation."""
    obj = loads(serialized.decode("utf-8"))
    if not isinstance(obj, Document):
        msg = f"Expected a Document instance. Got {type(obj)}"
        raise TypeError(msg)
    return obj


def _load_from_bytes(serialized: bytes) -> Serializable:
    """Return a document from a bytes representation."""
    return loads(serialized.decode("utf-8"))


def _identity(x: str) -> str:
    """Return the same object."""
    return x


# PUBLIC API


def create_lc_store(
    store: ByteStore,
    *,
    key_encoder: Callable[[str], str] | None = None,
) -> BaseStore[str, Serializable]:
    """Create a store for LangChain serializable objects from a bytes store.

    Args:
        store: A bytes store to use as the underlying store.
        key_encoder: A function to encode keys; if `None` uses identity function.

    Returns:
        A key-value store for `Document` objects.
    """
    return EncoderBackedStore(
        store,
        key_encoder or _identity,
        _dump_as_bytes,
        _load_from_bytes,
    )


def create_kv_docstore(
    store: ByteStore,
    *,
    key_encoder: Callable[[str], str] | None = None,
) -> BaseStore[str, Document]:
    """Create a store for langchain `Document` objects from a bytes store.

    This store does run time type checking to ensure that the values are
    `Document` objects.

    Args:
        store: A bytes store to use as the underlying store.
        key_encoder: A function to encode keys; if `None`, uses identity function.

    Returns:
        A key-value store for `Document` objects.
    """
    return EncoderBackedStore(
        store,
        key_encoder or _identity,
        _dump_document_as_bytes,
        _load_document_from_bytes,
    )

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/storage/_lc_store.py`

This file contains 93 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Callable`
- `typing import Any`
- `langchain_core.documents import Document`
- `langchain_core.load import Serializable, dumps, loads`
- `langchain_core.stores import BaseStore, ByteStore`
- `langchain_classic.storage.encoder_backed import EncoderBackedStore`

#### Functions

This file defines the following functions:

- `_dump_as_bytes(obj: Serializable)`
- `_dump_document_as_bytes(obj: Any)`
- `_load_document_from_bytes(serialized: bytes)`
- `_load_from_bytes(serialized: bytes)`
- `_identity(x: str)`
- `create_lc_store(
    store: ByteStore,
    *,
    key_encoder: Callable[[str], str] | None = None,
)`
- `create_kv_docstore(
    store: ByteStore,
    *,
    key_encoder: Callable[[str], str] | None = None,
)`

#### Documentation

This file contains 8 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/storage/_lc_store.py](../../../../libs/langchain/langchain_classic/storage/_lc_store.py)
- **Keyword Index**: [_lc_store.py_kw.md](./_lc_store.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

