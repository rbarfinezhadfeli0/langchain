# Documentation: test_messages.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/test_messages.py`
- **Type**: .py
- **Size**: 651 bytes
- **Lines**: 31

## Original Source

```py
from langchain_classic.schema.messages import __all__

EXPECTED_ALL = [
    "AIMessage",
    "AIMessageChunk",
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
    "message_to_dict",
    "get_buffer_string",
    "merge_content",
    "messages_from_dict",
    "messages_to_dict",
    "AnyMessage",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## Overview

This is a Python source file: `test_messages.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_all_imports()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
