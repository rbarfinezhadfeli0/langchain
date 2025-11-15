# File Documentation: libs/core/langchain_core/chat_loaders.py

## File Metadata

- **Path**: `libs/core/langchain_core/chat_loaders.py`
- **Filename**: `chat_loaders.py`
- **Extension**: `.py`
- **Size**: 601 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/chat_loaders.py`.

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

## High-Level Overview

**File**: `libs/core/langchain_core/chat_loaders.py`

This file contains 27 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `abc import ABC, abstractmethod`
- `collections.abc import Iterator`
- `langchain_core.chat_sessions import ChatSession`

#### Classes

This file defines the following classes:

- `BaseChatLoader`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/chat_loaders.py](../../../libs/core/langchain_core/chat_loaders.py)
- **Keyword Index**: [chat_loaders.py_kw.md](./chat_loaders.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

