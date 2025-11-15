# Documentation: test_structured_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_structured_parser.py`
- **Type**: .py
- **Size**: 1424 bytes
- **Lines**: 41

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

## Overview

This is a Python source file: `test_structured_parser.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test parsing structured output.

## Detailed Analysis

### Functions

#### `test_parse()`
- Returns: `None`

#### `test_output_type()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
