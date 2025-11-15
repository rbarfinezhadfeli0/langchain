# Documentation: stubs.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/stubs.py`
- **Type**: .py
- **Size**: 1343 bytes
- **Lines**: 50

## Original Source

```py
from typing import Any

from langchain_core.documents import Document
from langchain_core.messages import AIMessage, AIMessageChunk, HumanMessage


class AnyStr(str):
    __slots__ = ()

    def __eq__(self, other: object) -> bool:
        return isinstance(other, str)

    __hash__ = str.__hash__


# The code below creates version of pydantic models
# that will work in unit tests with AnyStr as id field

# Please note that the `id` field is assigned AFTER the model is created
# to workaround an issue with pydantic ignoring the __eq__ method on
# subclassed strings.


def _any_id_document(**kwargs: Any) -> Document:
    """Create a `Document` with an id field."""
    message = Document(**kwargs)
    message.id = AnyStr()
    return message


def _any_id_ai_message(**kwargs: Any) -> AIMessage:
    """Create an `AIMessage` with an any id field."""
    message = AIMessage(**kwargs)
    message.id = AnyStr()
    return message


def _any_id_ai_message_chunk(**kwargs: Any) -> AIMessageChunk:
    """Create an `AIMessageChunk` with an any id field."""
    message = AIMessageChunk(**kwargs)
    message.id = AnyStr()
    return message


def _any_id_human_message(**kwargs: Any) -> HumanMessage:
    """Create a `HumanMessage` with an any id field."""
    message = HumanMessage(**kwargs)
    message.id = AnyStr()
    return message

```

## Overview

This is a Python source file: `stubs.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Create a `Document` with an id field.

## Detailed Analysis

### Classes

#### `AnyStr`
- Inherits from: `str`

### Functions

#### `_any_id_document(**kwargs: Any)`
- Returns: `Document`

#### `_any_id_ai_message(**kwargs: Any)`
- Returns: `AIMessage`

#### `_any_id_ai_message_chunk(**kwargs: Any)`
- Returns: `AIMessageChunk`

#### `_any_id_human_message(**kwargs: Any)`
- Returns: `HumanMessage`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_stubs.py` or `libs_core_tests_unit_tests_stubs_test.py`
