# File Documentation: libs/core/tests/unit_tests/stubs.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/stubs.py`
- **Filename**: `stubs.py`
- **Extension**: `.py`
- **Size**: 1,343 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/stubs.py`.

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

## High-Level Overview

**File**: `libs/core/tests/unit_tests/stubs.py`

This file contains 50 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_core.documents import Document`
- `langchain_core.messages import AIMessage, AIMessageChunk, HumanMessage`

#### Classes

This file defines the following classes:

- `AnyStr`

#### Functions

This file defines the following functions:

- `_any_id_document(**kwargs: Any)`
- `_any_id_ai_message(**kwargs: Any)`
- `_any_id_ai_message_chunk(**kwargs: Any)`
- `_any_id_human_message(**kwargs: Any)`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/tests/unit_tests/stubs.py](../../../../libs/core/tests/unit_tests/stubs.py)
- **Keyword Index**: [stubs.py_kw.md](./stubs.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

