# File Documentation: libs/partners/anthropic/tests/unit_tests/test_output_parsers.py

## File Metadata

- **Path**: `libs/partners/anthropic/tests/unit_tests/test_output_parsers.py`
- **Filename**: `test_output_parsers.py`
- **Extension**: `.py`
- **Size**: 2,986 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/anthropic/tests/unit_tests/test_output_parsers.py`.

## Original Source

```py
from typing import Any, Literal

from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration
from pydantic import BaseModel

from langchain_anthropic.output_parsers import ToolsOutputParser

_CONTENT: list = [
    {
        "type": "text",
        "text": "thought",
    },
    {"type": "tool_use", "input": {"bar": 0}, "id": "1", "name": "_Foo1"},
    {
        "type": "text",
        "text": "thought",
    },
    {"type": "tool_use", "input": {"baz": "a"}, "id": "2", "name": "_Foo2"},
]

_RESULT: list = [ChatGeneration(message=AIMessage(_CONTENT))]  # type: ignore[misc]


class _Foo1(BaseModel):
    bar: int


class _Foo2(BaseModel):
    baz: Literal["a", "b"]


def test_tools_output_parser() -> None:
    output_parser = ToolsOutputParser()
    expected = [
        {
            "name": "_Foo1",
            "args": {"bar": 0},
            "id": "1",
            "index": 1,
            "type": "tool_call",
        },
        {
            "name": "_Foo2",
            "args": {"baz": "a"},
            "id": "2",
            "index": 3,
            "type": "tool_call",
        },
    ]
    actual = output_parser.parse_result(_RESULT)
    assert expected == actual


def test_tools_output_parser_args_only() -> None:
    output_parser = ToolsOutputParser(args_only=True)
    expected = [
        {"bar": 0},
        {"baz": "a"},
    ]
    actual = output_parser.parse_result(_RESULT)
    assert expected == actual

    expected = []
    actual = output_parser.parse_result([ChatGeneration(message=AIMessage(""))])  # type: ignore[misc]
    assert expected == actual


def test_tools_output_parser_first_tool_only() -> None:
    output_parser = ToolsOutputParser(first_tool_only=True)
    expected: Any = {
        "name": "_Foo1",
        "args": {"bar": 0},
        "id": "1",
        "index": 1,
        "type": "tool_call",
    }
    actual = output_parser.parse_result(_RESULT)
    assert expected == actual

    expected = None
    actual = output_parser.parse_result([ChatGeneration(message=AIMessage(""))])  # type: ignore[misc]
    assert expected == actual


def test_tools_output_parser_pydantic() -> None:
    output_parser = ToolsOutputParser(pydantic_schemas=[_Foo1, _Foo2])
    expected = [_Foo1(bar=0), _Foo2(baz="a")]
    actual = output_parser.parse_result(_RESULT)
    assert expected == actual


def test_tools_output_parser_empty_content() -> None:
    class ChartType(BaseModel):
        chart_type: Literal["pie", "line", "bar"]

    output_parser = ToolsOutputParser(
        first_tool_only=True,
        pydantic_schemas=[ChartType],
    )
    message = AIMessage(
        "",
        tool_calls=[
            {
                "name": "ChartType",
                "args": {"chart_type": "pie"},
                "id": "foo",
                "type": "tool_call",
            },
        ],
    )
    actual = output_parser.invoke(message)
    expected = ChartType(chart_type="pie")
    assert expected == actual

```

## High-Level Overview

**File**: `libs/partners/anthropic/tests/unit_tests/test_output_parsers.py`

This file contains 115 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any, Literal`
- `langchain_core.messages import AIMessage`
- `langchain_core.outputs import ChatGeneration`
- `pydantic import BaseModel`
- `langchain_anthropic.output_parsers import ToolsOutputParser`

#### Classes

This file defines the following classes:

- `_Foo1`
- `_Foo2`

#### Functions

This file defines the following functions:

- `test_tools_output_parser()`
- `test_tools_output_parser_args_only()`
- `test_tools_output_parser_first_tool_only()`
- `test_tools_output_parser_pydantic()`
- `test_tools_output_parser_empty_content()`

## Related Files

- **Source**: [libs/partners/anthropic/tests/unit_tests/test_output_parsers.py](../../../../../libs/partners/anthropic/tests/unit_tests/test_output_parsers.py)
- **Keyword Index**: [test_output_parsers.py_kw.md](./test_output_parsers.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

