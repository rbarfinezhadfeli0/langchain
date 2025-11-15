# Documentation: stubs.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/stubs.py`
- **Type**: .py
- **Size**: 1277 bytes
- **Lines**: 47

## Original Source

```py
from typing import Any

from langchain_core.documents import Document
from langchain_core.messages import AIMessage, AIMessageChunk, HumanMessage


class AnyStr(str):
    __slots__ = ()

    def __eq__(self, other: object) -> bool:
        return isinstance(other, str)


# The code below creates version of pydantic models
# that will work in unit tests with AnyStr as id field
# Please note that the `id` field is assigned AFTER the model is created
# to workaround an issue with pydantic ignoring the __eq__ method on
# subclassed strings.


def _AnyIdDocument(**kwargs: Any) -> Document:
    """Create a document with an id field."""
    message = Document(**kwargs)
    message.id = AnyStr()
    return message


def _AnyIdAIMessage(**kwargs: Any) -> AIMessage:
    """Create ai message with an any id field."""
    message = AIMessage(**kwargs)
    message.id = AnyStr()
    return message


def _AnyIdAIMessageChunk(**kwargs: Any) -> AIMessageChunk:
    """Create ai message with an any id field."""
    message = AIMessageChunk(**kwargs)
    message.id = AnyStr()
    return message


def _AnyIdHumanMessage(**kwargs: Any) -> HumanMessage:
    """Create a human with an any id field."""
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

Create a document with an id field.

## Detailed Analysis

### Classes

#### `AnyStr`
- Inherits from: `str`

### Functions

#### `_AnyIdDocument(**kwargs: Any)`
- Returns: `Document`

#### `_AnyIdAIMessage(**kwargs: Any)`
- Returns: `AIMessage`

#### `_AnyIdAIMessageChunk(**kwargs: Any)`
- Returns: `AIMessageChunk`

#### `_AnyIdHumanMessage(**kwargs: Any)`
- Returns: `HumanMessage`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_stubs.py` or `libs_langchain_v1_tests_unit_tests_stubs_test.py`
