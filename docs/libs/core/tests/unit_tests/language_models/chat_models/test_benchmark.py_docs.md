# File Documentation: libs/core/tests/unit_tests/language_models/chat_models/test_benchmark.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/language_models/chat_models/test_benchmark.py`
- **Filename**: `test_benchmark.py`
- **Extension**: `.py`
- **Size**: 462 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/language_models/chat_models/test_benchmark.py`.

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

## High-Level Overview

**File**: `libs/core/tests/unit_tests/language_models/chat_models/test_benchmark.py`

This file contains 22 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `time`
- `itertools import cycle`
- `langchain_core.language_models import GenericFakeChatModel`

#### Functions

This file defines the following functions:

- `test_benchmark_model()`

## Related Files

- **Source**: [libs/core/tests/unit_tests/language_models/chat_models/test_benchmark.py](../../../../../../libs/core/tests/unit_tests/language_models/chat_models/test_benchmark.py)
- **Keyword Index**: [test_benchmark.py_kw.md](./test_benchmark.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

