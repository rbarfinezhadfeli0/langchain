# File Documentation: libs/langchain/tests/unit_tests/output_parsers/test_structured_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_structured_parser.py`
- **Filename**: `test_structured_parser.py`
- **Extension**: `.py`
- **Size**: 1,424 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/output_parsers/test_structured_parser.py`.

## Original Source

```py
from typing import Any

from langchain_core.exceptions import OutputParserException

from langchain_classic.output_parsers import ResponseSchema, StructuredOutputParser


def test_parse() -> None:
    """Test parsing structured output."""
    response_schemas = [
        ResponseSchema(name="name", description="desc"),
        ResponseSchema(name="age", description="desc"),
    ]
    parser = StructuredOutputParser.from_response_schemas(response_schemas)

    # Test valid JSON input
    text = '```json\n{"name": "John", "age": 30}\n```'
    expected_result = {"name": "John", "age": 30}
    result = parser.parse(text)
    assert result == expected_result, f"Expected {expected_result}, but got {result}"

    # Test invalid JSON input
    text = '```json\n{"name": "John"}\n```'
    try:
        parser.parse(text)
    except OutputParserException:
        pass  # Test passes if OutputParserException is raised
    else:
        msg = f"Expected OutputParserException, but got {parser.parse(text)}"
        raise AssertionError(msg)


def test_output_type() -> None:
    """Test the output type of the structured output parser is Dict[str, Any]."""
    response_schemas = [
        ResponseSchema(name="name", description="desc"),
        ResponseSchema(name="age", description="desc"),
    ]
    parser = StructuredOutputParser.from_response_schemas(response_schemas)
    assert parser.OutputType == dict[str, Any]

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/output_parsers/test_structured_parser.py`

This file contains 41 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `langchain_core.exceptions import OutputParserException`
- `langchain_classic.output_parsers import ResponseSchema, StructuredOutputParser`

#### Functions

This file defines the following functions:

- `test_parse()`
- `test_output_type()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/output_parsers/test_structured_parser.py](../../../../../libs/langchain/tests/unit_tests/output_parsers/test_structured_parser.py)
- **Keyword Index**: [test_structured_parser.py_kw.md](./test_structured_parser.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

