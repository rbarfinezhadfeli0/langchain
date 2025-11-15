# File Documentation: libs/langchain/langchain_classic/storage/in_memory.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/storage/in_memory.py`
- **Filename**: `in_memory.py`
- **Extension**: `.py`
- **Size**: 369 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/storage/in_memory.py`.

## Original Source

```py
"""In memory store that is not thread safe and has no eviction policy.

This is a simple implementation of the BaseStore using a dictionary that is useful
primarily for unit testing purposes.
"""

from langchain_core.stores import InMemoryBaseStore, InMemoryByteStore, InMemoryStore

__all__ = [
    "InMemoryBaseStore",
    "InMemoryByteStore",
    "InMemoryStore",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/storage/in_memory.py`

This file contains 14 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.stores import InMemoryBaseStore, InMemoryByteStore, InMemoryStore`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/storage/in_memory.py](../../../../libs/langchain/langchain_classic/storage/in_memory.py)
- **Keyword Index**: [in_memory.py_kw.md](./in_memory.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

