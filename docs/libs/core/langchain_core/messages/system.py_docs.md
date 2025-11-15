# File Documentation: libs/core/langchain_core/messages/system.py

## File Metadata

- **Path**: `libs/core/langchain_core/messages/system.py`
- **Filename**: `system.py`
- **Extension**: `.py`
- **Size**: 2,140 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/messages/system.py`.

## Original Source

```py
"""System message."""

from typing import Any, Literal, cast, overload

from langchain_core.messages import content as types
from langchain_core.messages.base import BaseMessage, BaseMessageChunk


class SystemMessage(BaseMessage):
    """Message for priming AI behavior.

    The system message is usually passed in as the first of a sequence
    of input messages.

    Example:
        ```python
        from langchain_core.messages import HumanMessage, SystemMessage

        messages = [
            SystemMessage(content="You are a helpful assistant! Your name is Bob."),
            HumanMessage(content="What is your name?"),
        ]

        # Define a chat model and invoke it with the messages
        print(model.invoke(messages))
        ```
    """

    type: Literal["system"] = "system"
    """The type of the message (used for serialization)."""

    @overload
    def __init__(
        self,
        content: str | list[str | dict],
        **kwargs: Any,
    ) -> None: ...

    @overload
    def __init__(
        self,
        content: str | list[str | dict] | None = None,
        content_blocks: list[types.ContentBlock] | None = None,
        **kwargs: Any,
    ) -> None: ...

    def __init__(
        self,
        content: str | list[str | dict] | None = None,
        content_blocks: list[types.ContentBlock] | None = None,
        **kwargs: Any,
    ) -> None:
        """Specify `content` as positional arg or `content_blocks` for typing."""
        if content_blocks is not None:
            super().__init__(
                content=cast("str | list[str | dict]", content_blocks),
                **kwargs,
            )
        else:
            super().__init__(content=content, **kwargs)


class SystemMessageChunk(SystemMessage, BaseMessageChunk):
    """System Message chunk."""

    # Ignoring mypy re-assignment here since we're overriding the value
    # to make sure that the chunk variant can be discriminated from the
    # non-chunk variant.
    type: Literal["SystemMessageChunk"] = "SystemMessageChunk"  # type: ignore[assignment]
    """The type of the message (used for serialization)."""

```

## High-Level Overview

**File**: `libs/core/langchain_core/messages/system.py`

This file contains 71 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any, Literal, cast, overload`
- `langchain_core.messages import content as types`
- `langchain_core.messages.base import BaseMessage, BaseMessageChunk`

#### Classes

This file defines the following classes:

- `SystemMessage`
- `SystemMessageChunk`

#### Documentation

This file contains 5 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/messages/system.py](../../../../libs/core/langchain_core/messages/system.py)
- **Keyword Index**: [system.py_kw.md](./system.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

