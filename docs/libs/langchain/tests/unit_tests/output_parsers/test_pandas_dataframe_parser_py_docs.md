# Documentation: libs/langchain/tests/unit_tests/output_parsers/test_pandas_dataframe_parser.py

## File Metadata
- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_pandas_dataframe_parser.py`
- **Type**: .py
- **Size**: 3259 bytes (3.18 KB)
- **Lines**: 114
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Test PandasDataframeParser."""

from typing import Any

import pandas as pd
import pytest
from langchain_core.exceptions import OutputParserException

from langchain_classic.output_parsers.pandas_dataframe import (
    PandasDataFrameOutputParser,
)

df = pd.DataFrame(
    {
        "chicken": [1, 2, 3, 4],
        "veggies": [5, 4, 3, 2],
        "steak": [9, 8, 7, 6],
    },
)

parser = PandasDataFrameOutputParser(dataframe=df)


# Test Invalid Column
def test_pandas_output_parser_col_no_array() -> None:
    with pytest.raises(OutputParserException):
        parser.parse("column:num_legs")


# Test Column with invalid array (above DataFrame max index)
def test_pandas_output_parser_col_oob() -> None:
    with pytest.raises(OutputParserException):
        parser.parse("row:10")


# Test Column with array [x]
def test_pandas_output_parser_col_first_elem() -> None:
    expected_output = {"chicken": 1}
    actual_output = parser.parse("column:chicken[0]")
    assert actual_output == expected_output


# Test Column with array [x,y,z]
def test_pandas_output_parser_col_multi_elem() -> None:
    expected_output = {"chicken": pd.Series([1, 2], name="chicken", dtype="int64")}
    actual_output = parser.parse("column:chicken[0, 1]")
    for key in actual_output:
        assert expected_output["chicken"].equals(actual_output[key])


# Test Row with invalid row entry
def test_pandas_output_parser_row_no_array() -> None:
    with pytest.raises(OutputParserException):
        parser.parse("row:5")


# Test Row with valid row entry
def test_pandas_output_parser_row_first() -> None:
    expected_output = {"1": pd.Series({"chicken": 2, "veggies": 4, "steak": 8})}
    actual_output = parser.parse("row:1")
    assert actual_output["1"].equals(expected_output["1"])


# Test Row with invalid col entry
def test_pandas_output_parser_row_no_column() -> None:
    with pytest.raises(OutputParserException):
        parser.parse("row:1[num_legs]")


# Test Row with valid col entry
def test_pandas_output_parser_row_col_1() -> None:
    expected_output = {"1": 2}
    actual_output = parser.parse("row:1[chicken]")
    assert actual_output == expected_output


def test_pandas_output_parser_special_ops() -> None:
    actual_output = [
        {"mean": 3.0},
        {"median": 3.0},
        {"min": 2},
        {"max": 4},
        {"var": 1.0},
        {"std": 1.0},
        {"count": 3},
        {"quantile": 3.0},
    ]

    expected_output = [
        parser.parse("mean:chicken[1..3]"),
        parser.parse("median:chicken[1..3]"),
        parser.parse("min:chicken[1..3]"),
        parser.parse("max:chicken[1..3]"),
        parser.parse("var:chicken[1..3]"),
        parser.parse("std:chicken[1..3]"),
        parser.parse("count:chicken[1..3]"),
        parser.parse("quantile:chicken[1..3]"),
    ]

    assert actual_output == expected_output


def test_pandas_output_parser_invalid_special_op() -> None:
    with pytest.raises(OutputParserException):
        parser.parse("riemann_sum:chicken")


def test_pandas_output_parser_output_type() -> None:
    """Test pandas output parser output type.

    Test the output type of the pandas dataframe output parser is a pandas dataframe.
    """
    assert parser.OutputType == dict[str, Any]

```

---

## High-Level Overview

**Module Description:**
Test PandasDataframeParser.

**Summary:**
- **Imports**: 5 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 11 function definitions

---

## Detailed Walkthrough

### Functions

#### `test_pandas_output_parser_col_no_array()` (line 25)

#### `test_pandas_output_parser_col_oob()` (line 31)

#### `test_pandas_output_parser_col_first_elem()` (line 37)

#### `test_pandas_output_parser_col_multi_elem()` (line 44)

#### `test_pandas_output_parser_row_no_array()` (line 52)

#### `test_pandas_output_parser_row_first()` (line 58)

#### `test_pandas_output_parser_row_no_column()` (line 65)

#### `test_pandas_output_parser_row_col_1()` (line 71)

#### `test_pandas_output_parser_special_ops()` (line 77)

#### `test_pandas_output_parser_invalid_special_op()` (line 103)

#### `test_pandas_output_parser_output_type()` (line 108)

Test pandas output parser output type.

Test the output type of the pandas dataframe output parser is a pandas dataframe.

### Dependencies

**Imported modules:**
- `langchain_classic.output_parsers.pandas_dataframe.PandasDataFrameOutputParser`
- `langchain_core.exceptions.OutputParserException`
- `pandas`
- `pytest`
- `typing.Any`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain/tests/unit_tests/output_parsers/test_pandas_dataframe_parser.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
