# Documentation: test_benchmark.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/language_models/chat_models/test_benchmark.py`
- **Type**: .py
- **Size**: 462 bytes
- **Lines**: 22

## Original Source

```py
import time
from itertools import cycle

from langchain_core.language_models import GenericFakeChatModel


def test_benchmark_model() -> None:
    """Add rate limiter."""
    tic = time.time()

    model = GenericFakeChatModel(
        messages=cycle(["hello", "world", "!"]),
    )

    for _ in range(1_000):
        model.invoke("foo")
    toc = time.time()

    # Verify that the time taken to run the loop is less than 1 seconds

    assert (toc - tic) < 1

```

## Overview

This is a Python source file: `test_benchmark.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Add rate limiter.

## Detailed Analysis

### Functions

#### `test_benchmark_model()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
