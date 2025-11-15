# Documentation: messages.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/messages.py`
- **Type**: .py
- **Size**: 837 bytes
- **Lines**: 29

## Original Source

```py
"""Redefined messages as a work-around for pydantic issue with AnyStr.

The code below creates version of pydantic models
that will work in unit tests with AnyStr as id field
Please note that the `id` field is assigned AFTER the model is created
to workaround an issue with pydantic ignoring the __eq__ method on
subclassed strings.
"""

from typing import Any

from langchain_core.messages import HumanMessage, ToolMessage

from .any_str import AnyStr


def _AnyIdHumanMessage(**kwargs: Any) -> HumanMessage:
    """Create a human message with an any id field."""
    message = HumanMessage(**kwargs)
    message.id = AnyStr()
    return message


def _AnyIdToolMessage(**kwargs: Any) -> ToolMessage:
    """Create a tool message with an any id field."""
    message = ToolMessage(**kwargs)
    message.id = AnyStr()
    return message

```

## Overview

This is a Python source file: `messages.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Redefined messages as a work-around for pydantic issue with AnyStr.

The code below creates version of pydantic models
that will work in unit tests with AnyStr as id field
Please note that the `id` field is assigned AFTER the model is created
to workaround an issue with pydantic ignoring the __eq__ method on
subclassed strings.

## Detailed Analysis

### Functions

#### `_AnyIdHumanMessage(**kwargs: Any)`
- Returns: `HumanMessage`

#### `_AnyIdToolMessage(**kwargs: Any)`
- Returns: `ToolMessage`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_messages.py` or `libs_langchain_v1_tests_unit_tests_agents_messages_test.py`
