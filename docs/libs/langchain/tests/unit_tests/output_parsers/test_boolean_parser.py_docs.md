# File Documentation: libs/langchain/tests/unit_tests/output_parsers/test_boolean_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_boolean_parser.py`
- **Filename**: `test_boolean_parser.py`
- **Extension**: `.py`
- **Size**: 1,512 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/output_parsers/test_boolean_parser.py`.

## Original Source

```py
import re

import pytest

from langchain_classic.output_parsers.boolean import BooleanOutputParser


def test_boolean_output_parser_parse() -> None:
    parser = BooleanOutputParser()

    # Test valid input
    result = parser.parse("YES")
    assert result is True

    # Test valid input
    result = parser.parse("NO")
    assert result is False

    # Test valid input
    result = parser.parse("yes")
    assert result is True

    # Test valid input
    result = parser.parse("no")
    assert result is False

    # Test valid input
    result = parser.parse("Not relevant (NO)")
    assert result is False

    # Test valid input
    result = parser.parse("NOW this is relevant (YES)")
    assert result is True

    # Test ambiguous input
    with pytest.raises(
        ValueError,
        match=re.escape("Ambiguous response. Both YES and NO in received: YES NO."),
    ):
        parser.parse("YES NO")

    with pytest.raises(
        ValueError,
        match=re.escape("Ambiguous response. Both YES and NO in received: NO YES."),
    ):
        parser.parse("NO YES")
    # Bad input
    with pytest.raises(
        ValueError,
        match=re.escape(
            "BooleanOutputParser expected output value to include either YES or NO. "
            "Received BOOM."
        ),
    ):
        parser.parse("BOOM")


def test_boolean_output_parser_output_type() -> None:
    """Test the output type of the boolean output parser is a boolean."""
    assert BooleanOutputParser().OutputType is bool

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/output_parsers/test_boolean_parser.py`

This file contains 61 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `re`
- `pytest`
- `langchain_classic.output_parsers.boolean import BooleanOutputParser`

#### Functions

This file defines the following functions:

- `test_boolean_output_parser_parse()`
- `test_boolean_output_parser_output_type()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/output_parsers/test_boolean_parser.py](../../../../../libs/langchain/tests/unit_tests/output_parsers/test_boolean_parser.py)
- **Keyword Index**: [test_boolean_parser.py_kw.md](./test_boolean_parser.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

