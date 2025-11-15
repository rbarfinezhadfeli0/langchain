# Documentation: test_prompt_values.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/test_prompt_values.py`
- **Type**: .py
- **Size**: 734 bytes
- **Lines**: 26

## Original Source

```py
from langchain_core.messages import (
    AIMessage,
    AIMessageChunk,
    HumanMessage,
    HumanMessageChunk,
    SystemMessage,
    SystemMessageChunk,
    ToolMessage,
    ToolMessageChunk,
)
from langchain_core.prompt_values import ChatPromptValueConcrete


def test_chat_prompt_value_concrete() -> None:
    messages: list = [
        AIMessage("foo"),
        HumanMessage("foo"),
        SystemMessage("foo"),
        ToolMessage("foo", tool_call_id="foo"),
        AIMessageChunk(content="foo"),
        HumanMessageChunk(content="foo"),
        SystemMessageChunk(content="foo"),
        ToolMessageChunk(content="foo", tool_call_id="foo"),
    ]
    assert ChatPromptValueConcrete(messages=messages).messages == messages

```

## Overview

This is a Python source file: `test_prompt_values.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_chat_prompt_value_concrete()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
