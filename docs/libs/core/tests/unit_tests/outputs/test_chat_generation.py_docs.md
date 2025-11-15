# File Documentation: libs/core/tests/unit_tests/outputs/test_chat_generation.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/outputs/test_chat_generation.py`
- **Filename**: `test_chat_generation.py`
- **Extension**: `.py`
- **Size**: 804 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/outputs/test_chat_generation.py`.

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

## High-Level Overview

**File**: `libs/core/tests/unit_tests/outputs/test_chat_generation.py`

This file contains 31 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.messages import AIMessage`
- `langchain_core.outputs import ChatGeneration`

#### Functions

This file defines the following functions:

- `test_msg_with_text(content: str | list)`
- `test_msg_no_text(content: str | list)`

## Related Files

- **Source**: [libs/core/tests/unit_tests/outputs/test_chat_generation.py](../../../../../libs/core/tests/unit_tests/outputs/test_chat_generation.py)
- **Keyword Index**: [test_chat_generation.py_kw.md](./test_chat_generation.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

