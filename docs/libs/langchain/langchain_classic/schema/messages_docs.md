# Documentation: messages.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/schema/messages.py`
- **Type**: .py
- **Size**: 1048 bytes
- **Lines**: 52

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

## Overview

This is a Python source file: `messages.py`

- Imports external modules

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_messages.py` or `libs_langchain_langchain_classic_schema_messages_test.py`
