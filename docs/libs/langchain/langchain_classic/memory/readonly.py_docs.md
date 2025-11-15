# File Documentation: libs/langchain/langchain_classic/memory/readonly.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/memory/readonly.py`
- **Filename**: `readonly.py`
- **Extension**: `.py`
- **Size**: 763 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/memory/readonly.py`.

## Original Source

```py
from typing import Any

from langchain_classic.base_memory import BaseMemory


class ReadOnlySharedMemory(BaseMemory):
    """Memory wrapper that is read-only and cannot be changed."""

    memory: BaseMemory

    @property
    def memory_variables(self) -> list[str]:
        """Return memory variables."""
        return self.memory.memory_variables

    def load_memory_variables(self, inputs: dict[str, Any]) -> dict[str, str]:
        """Load memory variables from memory."""
        return self.memory.load_memory_variables(inputs)

    def save_context(self, inputs: dict[str, Any], outputs: dict[str, str]) -> None:
        """Nothing should be saved or changed."""

    def clear(self) -> None:
        """Nothing to clear, got a memory like a vault."""

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/memory/readonly.py`

This file contains 25 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_classic.base_memory import BaseMemory`

#### Classes

This file defines the following classes:

- `ReadOnlySharedMemory`

#### Documentation

This file contains 5 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/memory/readonly.py](../../../../libs/langchain/langchain_classic/memory/readonly.py)
- **Keyword Index**: [readonly.py_kw.md](./readonly.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

