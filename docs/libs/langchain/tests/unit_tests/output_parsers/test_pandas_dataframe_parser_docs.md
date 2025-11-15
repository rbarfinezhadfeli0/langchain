# Documentation: test_pandas_dataframe_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/output_parsers/test_pandas_dataframe_parser.py`
- **Type**: .py
- **Size**: 3259 bytes
- **Lines**: 114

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

## Overview

This is a Python source file: `test_pandas_dataframe_parser.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test PandasDataframeParser.

## Detailed Analysis

### Functions

#### `test_pandas_output_parser_col_no_array()`
- Returns: `None`

#### `test_pandas_output_parser_col_oob()`
- Returns: `None`

#### `test_pandas_output_parser_col_first_elem()`
- Returns: `None`

#### `test_pandas_output_parser_col_multi_elem()`
- Returns: `None`

#### `test_pandas_output_parser_row_no_array()`
- Returns: `None`

#### `test_pandas_output_parser_row_first()`
- Returns: `None`

#### `test_pandas_output_parser_row_no_column()`
- Returns: `None`

#### `test_pandas_output_parser_row_col_1()`
- Returns: `None`

#### `test_pandas_output_parser_special_ops()`
- Returns: `None`

#### `test_pandas_output_parser_invalid_special_op()`
- Returns: `None`

#### `test_pandas_output_parser_output_type()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
