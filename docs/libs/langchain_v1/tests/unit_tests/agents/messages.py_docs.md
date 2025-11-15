# File Documentation: libs/langchain_v1/tests/unit_tests/agents/messages.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/messages.py`
- **Filename**: `messages.py`
- **Extension**: `.py`
- **Size**: 837 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/unit_tests/agents/messages.py`.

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

## High-Level Overview

**File**: `libs/langchain_v1/tests/unit_tests/agents/messages.py`

This file contains 29 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_core.messages import HumanMessage, ToolMessage`
- `.any_str import AnyStr`

#### Functions

This file defines the following functions:

- `_AnyIdHumanMessage(**kwargs: Any)`
- `_AnyIdToolMessage(**kwargs: Any)`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain_v1/tests/unit_tests/agents/messages.py](../../../../../libs/langchain_v1/tests/unit_tests/agents/messages.py)
- **Keyword Index**: [messages.py_kw.md](./messages.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

