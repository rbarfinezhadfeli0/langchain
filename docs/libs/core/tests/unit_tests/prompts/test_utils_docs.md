# Documentation: test_utils.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/prompts/test_utils.py`
- **Type**: .py
- **Size**: 337 bytes
- **Lines**: 11

## Original Source

```py
"""Test functionality related to prompt utils."""

from langchain_core.example_selectors import sorted_values


def test_sorted_vals() -> None:
    """Test sorted values from dictionary."""
    test_dict = {"key2": "val2", "key1": "val1"}
    expected_response = ["val1", "val2"]
    assert sorted_values(test_dict) == expected_response

```

## Overview

This is a Python source file: `test_utils.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test functionality related to prompt utils.

## Detailed Analysis

### Functions

#### `test_sorted_vals()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
