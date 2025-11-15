# File Documentation: libs/langchain/tests/unit_tests/test_formatting.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/test_formatting.py`
- **Filename**: `test_formatting.py`
- **Extension**: `.py`
- **Size**: 982 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/test_formatting.py`.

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

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/test_formatting.py`

This file contains 32 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.utils import formatter`

#### Functions

This file defines the following functions:

- `test_valid_formatting()`
- `test_does_not_allow_args()`
- `test_allows_extra_kwargs()`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/test_formatting.py](../../../../libs/langchain/tests/unit_tests/test_formatting.py)
- **Keyword Index**: [test_formatting.py_kw.md](./test_formatting.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

