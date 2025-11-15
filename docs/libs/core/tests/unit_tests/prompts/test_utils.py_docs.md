# File Documentation: libs/core/tests/unit_tests/prompts/test_utils.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/prompts/test_utils.py`
- **Filename**: `test_utils.py`
- **Extension**: `.py`
- **Size**: 337 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/prompts/test_utils.py`.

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

## High-Level Overview

**File**: `libs/core/tests/unit_tests/prompts/test_utils.py`

This file contains 11 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.example_selectors import sorted_values`

#### Functions

This file defines the following functions:

- `test_sorted_vals()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/tests/unit_tests/prompts/test_utils.py](../../../../../libs/core/tests/unit_tests/prompts/test_utils.py)
- **Keyword Index**: [test_utils.py_kw.md](./test_utils.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

