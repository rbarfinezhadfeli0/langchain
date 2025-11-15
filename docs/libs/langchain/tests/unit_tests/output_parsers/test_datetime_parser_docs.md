# Documentation: test_datetime_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_datetime_parser.py`
- **Type**: .py
- **Size**: 1170 bytes
- **Lines**: 40

## Original Source

```py
from datetime import datetime

import pytest
from langchain_core.exceptions import OutputParserException

from langchain_classic.output_parsers.datetime import DatetimeOutputParser


def test_datetime_output_parser_parse() -> None:
    parser = DatetimeOutputParser()

    # Test valid input
    date = datetime.now()  # noqa: DTZ005
    datestr = date.strftime(parser.format)
    result = parser.parse(datestr)
    assert result == date

    # Test valid input
    parser.format = "%Y-%m-%dT%H:%M:%S"
    datestr = date.strftime(parser.format)
    result = parser.parse(datestr)
    assert result.year == date.year
    assert result.month == date.month
    assert result.day == date.day
    assert result.hour == date.hour
    assert result.minute == date.minute
    assert result.second == date.second

    # Test valid input
    parser.format = "%H:%M:%S"
    datestr = date.strftime(parser.format)
    result = parser.parse(datestr)
    assert result.hour == date.hour
    assert result.minute == date.minute
    assert result.second == date.second

    # Test invalid input
    with pytest.raises(OutputParserException):
        parser.parse("Invalid date string")

```

## Overview

This is a Python source file: `test_datetime_parser.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_datetime_output_parser_parse()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
