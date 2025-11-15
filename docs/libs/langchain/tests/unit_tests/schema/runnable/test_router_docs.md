# Documentation: test_router.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/runnable/test_router.py`
- **Type**: .py
- **Size**: 190 bytes
- **Lines**: 8

## Original Source

```py
from langchain_classic.schema.runnable.router import __all__

EXPECTED_ALL = ["RouterInput", "RouterRunnable"]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## Overview

This is a Python source file: `test_router.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_all_imports()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
