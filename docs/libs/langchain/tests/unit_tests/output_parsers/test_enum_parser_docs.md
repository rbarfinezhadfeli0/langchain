# Documentation: test_enum_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_enum_parser.py`
- **Type**: .py
- **Size**: 858 bytes
- **Lines**: 36

## Original Source

```py
from enum import Enum

import pytest
from langchain_core.exceptions import OutputParserException

from langchain_classic.output_parsers.enum import EnumOutputParser


class Colors(Enum):
    RED = "red"
    GREEN = "green"
    BLUE = "blue"


def test_enum_output_parser_parse() -> None:
    parser = EnumOutputParser(enum=Colors)

    # Test valid inputs
    result = parser.parse("red")
    assert result == Colors.RED

    result = parser.parse("green")
    assert result == Colors.GREEN

    result = parser.parse("blue")
    assert result == Colors.BLUE

    # Test invalid input
    with pytest.raises(OutputParserException):
        parser.parse("INVALID")


def test_enum_output_parser_output_type() -> None:
    """Test the output type of the enum output parser is the expected enum."""
    assert EnumOutputParser(enum=Colors).OutputType is Colors

```

## Overview

This is a Python source file: `test_enum_parser.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Test the output type of the enum output parser is the expected enum.

## Detailed Analysis

### Classes

#### `Colors`
- Inherits from: `Enum`

### Functions

#### `test_enum_output_parser_parse()`
- Returns: `None`

#### `test_enum_output_parser_output_type()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
