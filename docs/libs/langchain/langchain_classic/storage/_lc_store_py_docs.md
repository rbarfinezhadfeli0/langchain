# Documentation: libs/langchain/langchain_classic/storage/_lc_store.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/storage/_lc_store.py`
- **Type**: .py
- **Size**: 2604 bytes (2.54 KB)
- **Lines**: 93
- **Last Modified**: 1763196664.0

---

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

---

## High-Level Overview

**Module Description:**
Create a key-value store for any langchain serializable object.

**Summary:**
- **Imports**: 9 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 7 function definitions

---

## Detailed Walkthrough

### Functions

#### `_dump_as_bytes(obj)` (line 13)

Return a bytes representation of a `Document`.

#### `_dump_document_as_bytes(obj)` (line 18)

Return a bytes representation of a `Document`.

#### `_load_document_from_bytes(serialized)` (line 26)

Return a document from a bytes representation.

#### `_load_from_bytes(serialized)` (line 35)

Return a document from a bytes representation.

#### `_identity(x)` (line 40)

Return the same object.

#### `create_lc_store(store)` (line 48)

Create a store for LangChain serializable objects from a bytes store.

Args:
    store: A bytes store to use as the underlying store.
    key_encoder: A function to encode keys; if `None` uses identity function.

Returns:
    A key-value store for `Document` objects.

#### `create_kv_docstore(store)` (line 70)

Create a store for langchain `Document` objects from a bytes store.

This store does run time type checking to ensure that the values are
`Document` objects.

Args:
    store: A bytes store to use as the underlying store.
    key_encoder: A function to encode keys; if `None`, uses identity function.

Returns:
    A key-value store for `Document` objects.

### Dependencies

**Imported modules:**
- `collections.abc.Callable`
- `langchain_classic.storage.encoder_backed.EncoderBackedStore`
- `langchain_core.documents.Document`
- `langchain_core.load.Serializable`
- `langchain_core.load.dumps`
- `langchain_core.load.loads`
- `langchain_core.stores.BaseStore`
- `langchain_core.stores.ByteStore`
- `typing.Any`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/storage/_lc_store_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
