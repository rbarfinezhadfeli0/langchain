# Documentation: modifier.py

## File Metadata

- **Path**: `libs/core/langchain_core/messages/modifier.py`
- **Type**: .py
- **Size**: 875 bytes
- **Lines**: 34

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

## Overview

This is a Python source file: `modifier.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Message responsible for deleting other messages.

## Detailed Analysis

### Classes

#### `RemoveMessage`
- Inherits from: `BaseMessage`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_modifier.py` or `libs_core_langchain_core_messages_modifier_test.py`
