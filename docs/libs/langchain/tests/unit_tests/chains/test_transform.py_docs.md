# File Documentation: libs/langchain/tests/unit_tests/chains/test_transform.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_transform.py`
- **Filename**: `test_transform.py`
- **Extension**: `.py`
- **Size**: 1,339 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/chains/test_transform.py`.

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

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/chains/test_transform.py`

This file contains 44 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `re`
- `pytest`
- `langchain_classic.chains.transform import TransformChain`

#### Functions

This file defines the following functions:

- `dummy_transform(inputs: dict[str, str])`
- `test_transform_chain()`
- `test_transform_chain_bad_inputs()`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/chains/test_transform.py](../../../../../libs/langchain/tests/unit_tests/chains/test_transform.py)
- **Keyword Index**: [test_transform.py_kw.md](./test_transform.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

