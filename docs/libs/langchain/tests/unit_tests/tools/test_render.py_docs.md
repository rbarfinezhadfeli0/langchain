# File Documentation: libs/langchain/tests/unit_tests/tools/test_render.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/tools/test_render.py`
- **Filename**: `test_render.py`
- **Extension**: `.py`
- **Size**: 1,168 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/tools/test_render.py`.

## Original Source

```py
import pytest
from langchain_core.tools import BaseTool, tool

from langchain_classic.tools.render import (
    render_text_description,
    render_text_description_and_args,
)


@tool
def search(query: str) -> str:  # noqa: ARG001
    """Lookup things online."""
    return "foo"


@tool
def calculator(expression: str) -> str:  # noqa: ARG001
    """Do math."""
    return "bar"


@pytest.fixture
def tools() -> list[BaseTool]:
    return [search, calculator]


def test_render_text_description(tools: list[BaseTool]) -> None:
    tool_string = render_text_description(tools)
    expected_string = """search(query: str) -> str - Lookup things online.
calculator(expression: str) -> str - Do math."""
    assert tool_string == expected_string


def test_render_text_description_and_args(tools: list[BaseTool]) -> None:
    tool_string = render_text_description_and_args(tools)
    expected_string = """search(query: str) -> str - Lookup things online., \
args: {'query': {'title': 'Query', 'type': 'string'}}
calculator(expression: str) -> str - Do math., \
args: {'expression': {'title': 'Expression', 'type': 'string'}}"""
    assert tool_string == expected_string

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/tools/test_render.py`

This file contains 41 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.tools import BaseTool, tool`
- `langchain_classic.tools.render import (`

#### Functions

This file defines the following functions:

- `search(query: str)`
- `calculator(expression: str)`
- `tools()`
- `test_render_text_description(tools: list[BaseTool])`
- `test_render_text_description_and_args(tools: list[BaseTool])`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/tools/test_render.py](../../../../../libs/langchain/tests/unit_tests/tools/test_render.py)
- **Keyword Index**: [test_render.py_kw.md](./test_render.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

