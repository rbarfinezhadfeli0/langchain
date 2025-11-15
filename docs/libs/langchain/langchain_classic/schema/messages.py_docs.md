# File Documentation: libs/langchain/langchain_classic/schema/messages.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/schema/messages.py`
- **Filename**: `messages.py`
- **Extension**: `.py`
- **Size**: 1,048 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/schema/messages.py`.

## Original Source

```py
from langchain_core.messages import (
    AIMessage,
    AIMessageChunk,
    AnyMessage,
    BaseMessage,
    BaseMessageChunk,
    ChatMessage,
    ChatMessageChunk,
    FunctionMessage,
    FunctionMessageChunk,
    HumanMessage,
    HumanMessageChunk,
    SystemMessage,
    SystemMessageChunk,
    ToolMessage,
    ToolMessageChunk,
    _message_from_dict,
    get_buffer_string,
    merge_content,
    message_to_dict,
    messages_from_dict,
    messages_to_dict,
)

# Backwards compatibility.
_message_to_dict = message_to_dict

__all__ = [
    "AIMessage",
    "AIMessageChunk",
    "AnyMessage",
    "BaseMessage",
    "BaseMessageChunk",
    "ChatMessage",
    "ChatMessageChunk",
    "FunctionMessage",
    "FunctionMessageChunk",
    "HumanMessage",
    "HumanMessageChunk",
    "SystemMessage",
    "SystemMessageChunk",
    "ToolMessage",
    "ToolMessageChunk",
    "_message_from_dict",
    "_message_to_dict",
    "get_buffer_string",
    "merge_content",
    "message_to_dict",
    "messages_from_dict",
    "messages_to_dict",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/schema/messages.py`

This file contains 52 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.messages import (`

## Related Files

- **Source**: [libs/langchain/langchain_classic/schema/messages.py](../../../../libs/langchain/langchain_classic/schema/messages.py)
- **Keyword Index**: [messages.py_kw.md](./messages.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

