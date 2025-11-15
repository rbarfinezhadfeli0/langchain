# File Documentation: libs/langchain/tests/unit_tests/output_parsers/test_datetime_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_datetime_parser.py`
- **Filename**: `test_datetime_parser.py`
- **Extension**: `.py`
- **Size**: 1,170 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/output_parsers/test_datetime_parser.py`.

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

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/output_parsers/test_datetime_parser.py`

This file contains 40 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `datetime import datetime`
- `pytest`
- `langchain_core.exceptions import OutputParserException`
- `langchain_classic.output_parsers.datetime import DatetimeOutputParser`

#### Functions

This file defines the following functions:

- `test_datetime_output_parser_parse()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/output_parsers/test_datetime_parser.py](../../../../../libs/langchain/tests/unit_tests/output_parsers/test_datetime_parser.py)
- **Keyword Index**: [test_datetime_parser.py_kw.md](./test_datetime_parser.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

