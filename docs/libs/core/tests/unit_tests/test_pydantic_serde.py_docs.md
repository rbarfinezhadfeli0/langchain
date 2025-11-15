# File Documentation: libs/core/tests/unit_tests/test_pydantic_serde.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/test_pydantic_serde.py`
- **Filename**: `test_pydantic_serde.py`
- **Extension**: `.py`
- **Size**: 1,763 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/test_pydantic_serde.py`.

## Original Source

```py
"""Test pydantic SerDe.

A set of tests that verifies that Union discrimination works correctly with
the various pydantic base models.

These tests can uncover issues that will also arise during regular instantiation
of the models (i.e., not necessarily from loading or dumping JSON).
"""

import pytest
from pydantic import RootModel, ValidationError

from langchain_core.messages import (
    AIMessage,
    AIMessageChunk,
    AnyMessage,
    ChatMessage,
    ChatMessageChunk,
    FunctionMessage,
    FunctionMessageChunk,
    HumanMessage,
    HumanMessageChunk,
    SystemMessage,
    SystemMessageChunk,
)


def test_serde_any_message() -> None:
    """Test AnyMessage() serder."""
    lc_objects = [
        HumanMessage(content="human"),
        HumanMessageChunk(content="human"),
        AIMessage(content="ai"),
        AIMessageChunk(content="ai"),
        SystemMessage(content="sys"),
        SystemMessageChunk(content="sys"),
        FunctionMessage(
            name="func",
            content="func",
        ),
        FunctionMessageChunk(
            name="func",
            content="func",
        ),
        ChatMessage(
            role="human",
            content="human",
        ),
        ChatMessageChunk(
            role="human",
            content="human",
        ),
    ]

    model = RootModel[AnyMessage]

    for lc_object in lc_objects:
        d = lc_object.model_dump()
        assert "type" in d, f"Missing key `type` for {type(lc_object)}"
        obj1 = model.model_validate(d)
        assert type(obj1.root) is type(lc_object), f"failed for {type(lc_object)}"

    with pytest.raises((TypeError, ValidationError)):
        # Make sure that specifically validation error is raised
        model.model_validate({})

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/test_pydantic_serde.py`

This file contains 66 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `pydantic import RootModel, ValidationError`
- `langchain_core.messages import (`

#### Functions

This file defines the following functions:

- `test_serde_any_message()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/tests/unit_tests/test_pydantic_serde.py](../../../../libs/core/tests/unit_tests/test_pydantic_serde.py)
- **Keyword Index**: [test_pydantic_serde.py_kw.md](./test_pydantic_serde.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

