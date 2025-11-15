# File Documentation: libs/langchain/tests/unit_tests/output_parsers/test_enum_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_enum_parser.py`
- **Filename**: `test_enum_parser.py`
- **Extension**: `.py`
- **Size**: 858 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/output_parsers/test_enum_parser.py`.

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

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/output_parsers/test_enum_parser.py`

This file contains 36 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `enum import Enum`
- `pytest`
- `langchain_core.exceptions import OutputParserException`
- `langchain_classic.output_parsers.enum import EnumOutputParser`

#### Classes

This file defines the following classes:

- `Colors`

#### Functions

This file defines the following functions:

- `test_enum_output_parser_parse()`
- `test_enum_output_parser_output_type()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/output_parsers/test_enum_parser.py](../../../../../libs/langchain/tests/unit_tests/output_parsers/test_enum_parser.py)
- **Keyword Index**: [test_enum_parser.py_kw.md](./test_enum_parser.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

