# Documentation: pydantic.py

## File Metadata

- **Path**: `libs/standard-tests/langchain_tests/utils/pydantic.py`
- **Type**: .py
- **Size**: 341 bytes
- **Lines**: 15

## Original Source

```py
"""Utilities for working with pydantic models."""


def get_pydantic_major_version() -> int:
    """Get the major version of Pydantic."""
    try:
        import pydantic  # noqa: PLC0415

        return int(pydantic.__version__.split(".")[0])
    except ImportError:
        return 0


PYDANTIC_MAJOR_VERSION = get_pydantic_major_version()

```

## Overview

This is a Python source file: `pydantic.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Utilities for working with pydantic models.

## Detailed Analysis

### Functions

#### `get_pydantic_major_version()`
- Returns: `int`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_pydantic.py` or `libs_standard-tests_langchain_tests_utils_pydantic_test.py`
