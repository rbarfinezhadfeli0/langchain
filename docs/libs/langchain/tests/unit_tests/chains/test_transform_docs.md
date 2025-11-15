# Documentation: test_transform.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_transform.py`
- **Type**: .py
- **Size**: 1339 bytes
- **Lines**: 44

## Original Source

```py
"""Test transform chain."""

import re

import pytest

from langchain_classic.chains.transform import TransformChain


def dummy_transform(inputs: dict[str, str]) -> dict[str, str]:
    """Transform a dummy input for tests."""
    outputs = inputs
    outputs["greeting"] = f"{inputs['first_name']} {inputs['last_name']} says hello"
    del outputs["first_name"]
    del outputs["last_name"]
    return outputs


def test_transform_chain() -> None:
    """Test basic transform chain."""
    transform_chain = TransformChain(
        input_variables=["first_name", "last_name"],
        output_variables=["greeting"],
        transform=dummy_transform,
    )
    input_dict = {"first_name": "Leroy", "last_name": "Jenkins"}
    response = transform_chain(input_dict)
    expected_response = {"greeting": "Leroy Jenkins says hello"}
    assert response == expected_response


def test_transform_chain_bad_inputs() -> None:
    """Test basic transform chain."""
    transform_chain = TransformChain(
        input_variables=["first_name", "last_name"],
        output_variables=["greeting"],
        transform=dummy_transform,
    )
    input_dict = {"name": "Leroy", "last_name": "Jenkins"}
    with pytest.raises(
        ValueError, match=re.escape("Missing some input keys: {'first_name'}")
    ):
        _ = transform_chain(input_dict)

```

## Overview

This is a Python source file: `test_transform.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test transform chain.

## Detailed Analysis

### Functions

#### `dummy_transform(inputs: dict[str, str])`
- Returns: `dict[str, str]`

#### `test_transform_chain()`
- Returns: `None`

#### `test_transform_chain_bad_inputs()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
