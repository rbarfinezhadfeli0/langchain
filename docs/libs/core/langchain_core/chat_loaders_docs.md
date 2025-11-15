# Documentation: chat_loaders.py

## File Metadata

- **Path**: `libs/core/langchain_core/chat_loaders.py`
- **Type**: .py
- **Size**: 601 bytes
- **Lines**: 27

## Original Source

```py
"""Chat loaders."""

from abc import ABC, abstractmethod
from collections.abc import Iterator

from langchain_core.chat_sessions import ChatSession


class BaseChatLoader(ABC):
    """Base class for chat loaders."""

    @abstractmethod
    def lazy_load(self) -> Iterator[ChatSession]:
        """Lazy load the chat sessions.

        Returns:
            An iterator of chat sessions.
        """

    def load(self) -> list[ChatSession]:
        """Eagerly load the chat sessions into memory.

        Returns:
            A list of chat sessions.
        """
        return list(self.lazy_load())

```

## Overview

This is a Python source file: `chat_loaders.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Chat loaders.

## Detailed Analysis

### Classes

#### `BaseChatLoader`
- Inherits from: `ABC`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_chat_loaders.py` or `libs_core_langchain_core_chat_loaders_test.py`
