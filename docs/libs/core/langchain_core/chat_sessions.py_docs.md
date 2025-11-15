# File Documentation: libs/core/langchain_core/chat_sessions.py

## File Metadata

- **Path**: `libs/core/langchain_core/chat_sessions.py`
- **Filename**: `chat_sessions.py`
- **Extension**: `.py`
- **Size**: 564 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/chat_sessions.py`.

## Original Source

```py
"""**Chat Sessions** are a collection of messages and function calls."""

from collections.abc import Sequence
from typing import TypedDict

from langchain_core.messages import BaseMessage


class ChatSession(TypedDict, total=False):
    """Chat Session.

    Chat Session represents a single conversation, channel, or other group of messages.
    """

    messages: Sequence[BaseMessage]
    """A sequence of the LangChain chat messages loaded from the source."""
    functions: Sequence[dict]
    """A sequence of the function calling specs for the messages."""

```

## High-Level Overview

**File**: `libs/core/langchain_core/chat_sessions.py`

This file contains 19 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Sequence`
- `typing import TypedDict`
- `langchain_core.messages import BaseMessage`

#### Classes

This file defines the following classes:

- `ChatSession`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/chat_sessions.py](../../../libs/core/langchain_core/chat_sessions.py)
- **Keyword Index**: [chat_sessions.py_kw.md](./chat_sessions.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

