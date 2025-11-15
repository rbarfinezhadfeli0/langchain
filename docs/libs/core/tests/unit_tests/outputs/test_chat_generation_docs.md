# Documentation: test_chat_generation.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/outputs/test_chat_generation.py`
- **Type**: .py
- **Size**: 804 bytes
- **Lines**: 31

## Original Source

```py
import pytest

from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration


@pytest.mark.parametrize(
    "content",
    [
        "foo",
        ["foo"],
        [{"text": "foo", "type": "text"}],
        [
            {"tool_use": {}, "type": "tool_use"},
            {"text": "foo", "type": "text"},
            "bar",
        ],
    ],
)
def test_msg_with_text(content: str | list) -> None:
    expected = "foo"
    actual = ChatGeneration(message=AIMessage(content=content)).text
    assert actual == expected


@pytest.mark.parametrize("content", [[], [{"tool_use": {}, "type": "tool_use"}]])
def test_msg_no_text(content: str | list) -> None:
    expected = ""
    actual = ChatGeneration(message=AIMessage(content=content)).text
    assert actual == expected

```

## Overview

This is a Python source file: `test_chat_generation.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_msg_with_text(content: str | list)`
- Returns: `None`

#### `test_msg_no_text(content: str | list)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
