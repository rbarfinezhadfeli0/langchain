# Documentation: test_setup.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/test_setup.py`
- **Type**: .py
- **Size**: 435 bytes
- **Lines**: 16

## Original Source

```py
import time

import pytest
from blockbuster import BlockingError

from langchain_core import sys_info


async def test_blockbuster_setup() -> None:
    """Check if blockbuster is correctly setup."""
    # Blocking call outside of langchain_core is allowed.
    time.sleep(0.01)  # noqa: ASYNC251
    with pytest.raises(BlockingError):
        # Blocking call from langchain_core raises BlockingError.
        sys_info.print_sys_info()

```

## Overview

This is a Python source file: `test_setup.py`

- Contains function definitions
- Imports external modules
- Uses asynchronous programming

### Module Documentation

Check if blockbuster is correctly setup.

## Detailed Analysis

### Functions

#### `test_blockbuster_setup()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
