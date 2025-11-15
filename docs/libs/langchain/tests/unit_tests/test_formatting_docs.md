# Documentation: test_formatting.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/test_formatting.py`
- **Type**: .py
- **Size**: 982 bytes
- **Lines**: 32

## Original Source

```py
"""Test formatting functionality."""

import pytest
from langchain_core.utils import formatter


def test_valid_formatting() -> None:
    """Test formatting works as expected."""
    template = "This is a {foo} test."
    output = formatter.format(template, foo="good")
    expected_output = "This is a good test."
    assert output == expected_output


def test_does_not_allow_args() -> None:
    """Test formatting raises error when args are provided."""
    template = "This is a {} test."
    with pytest.raises(
        ValueError,
        match="No arguments should be provided, "
        "everything should be passed as keyword arguments",
    ):
        formatter.format(template, "good")


def test_allows_extra_kwargs() -> None:
    """Test formatting allows extra keyword arguments."""
    template = "This is a {foo} test."
    output = formatter.format(template, foo="good", bar="oops")
    expected_output = "This is a good test."
    assert output == expected_output

```

## Overview

This is a Python source file: `test_formatting.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test formatting functionality.

## Detailed Analysis

### Functions

#### `test_valid_formatting()`
- Returns: `None`

#### `test_does_not_allow_args()`
- Returns: `None`

#### `test_allows_extra_kwargs()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
