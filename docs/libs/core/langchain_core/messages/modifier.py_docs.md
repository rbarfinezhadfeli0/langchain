# File Documentation: libs/core/langchain_core/messages/modifier.py

## File Metadata

- **Path**: `libs/core/langchain_core/messages/modifier.py`
- **Filename**: `modifier.py`
- **Extension**: `.py`
- **Size**: 875 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/messages/modifier.py`.

## Original Source

```py
"""Message responsible for deleting other messages."""

from typing import Any, Literal

from langchain_core.messages.base import BaseMessage


class RemoveMessage(BaseMessage):
    """Message responsible for deleting other messages."""

    type: Literal["remove"] = "remove"
    """The type of the message (used for serialization)."""

    def __init__(
        self,
        id: str,
        **kwargs: Any,
    ) -> None:
        """Create a RemoveMessage.

        Args:
            id: The ID of the message to remove.
            **kwargs: Additional fields to pass to the message.

        Raises:
            ValueError: If the 'content' field is passed in kwargs.

        """
        if kwargs.pop("content", None):
            msg = "RemoveMessage does not support 'content' field."
            raise ValueError(msg)

        super().__init__("", id=id, **kwargs)

```

## High-Level Overview

**File**: `libs/core/langchain_core/messages/modifier.py`

This file contains 34 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any, Literal`
- `langchain_core.messages.base import BaseMessage`

#### Classes

This file defines the following classes:

- `RemoveMessage`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/messages/modifier.py](../../../../libs/core/langchain_core/messages/modifier.py)
- **Keyword Index**: [modifier.py_kw.md](./modifier.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

