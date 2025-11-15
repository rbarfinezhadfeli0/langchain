# Documentation: in_memory.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/storage/in_memory.py`
- **Type**: .py
- **Size**: 369 bytes
- **Lines**: 14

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

## Overview

This is a Python source file: `in_memory.py`

- Imports external modules

### Module Documentation

In memory store that is not thread safe and has no eviction policy.

This is a simple implementation of the BaseStore using a dictionary that is useful
primarily for unit testing purposes.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_in_memory.py` or `libs_langchain_langchain_classic_storage_in_memory_test.py`
