# Documentation: readonly.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/memory/readonly.py`
- **Type**: .py
- **Size**: 763 bytes
- **Lines**: 25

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

## Overview

This is a Python source file: `readonly.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Memory wrapper that is read-only and cannot be changed.

## Detailed Analysis

### Classes

#### `ReadOnlySharedMemory`
- Inherits from: `BaseMemory`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_readonly.py` or `libs_langchain_langchain_classic_memory_readonly_test.py`
