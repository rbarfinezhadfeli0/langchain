# File Documentation: libs/langchain/tests/unit_tests/stubs.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/stubs.py`
- **Filename**: `stubs.py`
- **Extension**: `.py`
- **Size**: 639 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/stubs.py`.

## Original Source

```py
from langchain_core.messages import AIMessage, AIMessageChunk
from pydantic import BaseModel


class _AnyIDMixin(BaseModel):
    def __eq__(self, other: object) -> bool:
        if isinstance(other, BaseModel):
            dump = self.model_dump()
            dump.pop("id")
            other_dump = other.model_dump()
            other_dump.pop("id")
            return dump == other_dump
        return False

    __hash__ = None  # type: ignore[assignment]


class _AnyIdAIMessage(AIMessage, _AnyIDMixin):
    """AIMessage with any ID."""


class _AnyIdAIMessageChunk(AIMessageChunk, _AnyIDMixin):
    """AIMessageChunk with any ID."""

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/stubs.py`

This file contains 24 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.messages import AIMessage, AIMessageChunk`
- `pydantic import BaseModel`

#### Classes

This file defines the following classes:

- `_AnyIDMixin`
- `_AnyIdAIMessage`
- `_AnyIdAIMessageChunk`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/stubs.py](../../../../libs/langchain/tests/unit_tests/stubs.py)
- **Keyword Index**: [stubs.py_kw.md](./stubs.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

