# Documentation: test_utils.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/test_utils.py`
- **Type**: .py
- **Size**: 414 bytes
- **Lines**: 16

## Original Source

```py
import re

import pytest
from langchain_core.utils import check_package_version


def test_check_package_version_pass() -> None:
    check_package_version("PyYAML", gte_version="5.4.1")


def test_check_package_version_fail() -> None:
    with pytest.raises(
        ValueError, match=re.escape("Expected PyYAML version to be < 5.4.1. Received ")
    ):
        check_package_version("PyYAML", lt_version="5.4.1")

```

## Overview

This is a Python source file: `test_utils.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_check_package_version_pass()`
- Returns: `None`

#### `test_check_package_version_fail()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
