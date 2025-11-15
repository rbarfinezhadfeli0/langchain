# Documentation: libs/core/tests/unit_tests/runnables/test_concurrency.py

## File Metadata
- **Path**: `libs/core/tests/unit_tests/runnables/test_concurrency.py`
- **Type**: .py
- **Size**: 3944 bytes (3.85 KB)
- **Lines**: 146
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Test concurrency behavior of batch and async batch operations."""

import asyncio
import time
from threading import Lock
from typing import TYPE_CHECKING, Any

import pytest

from langchain_core.runnables import RunnableConfig, RunnableLambda

if TYPE_CHECKING:
    from langchain_core.runnables.base import Runnable


@pytest.mark.asyncio
async def test_abatch_concurrency() -> None:
    """Test that abatch respects max_concurrency."""
    running_tasks = 0
    max_running_tasks = 0
    lock = asyncio.Lock()

    async def tracked_function(x: Any) -> str:
        nonlocal running_tasks, max_running_tasks
        async with lock:
            running_tasks += 1
            max_running_tasks = max(max_running_tasks, running_tasks)

        await asyncio.sleep(0.1)  # Simulate work

        async with lock:
            running_tasks -= 1

        return f"Completed {x}"

    runnable: Runnable = RunnableLambda(tracked_function)
    num_tasks = 10
    max_concurrency = 3

    config = RunnableConfig(max_concurrency=max_concurrency)
    results = await runnable.abatch(list(range(num_tasks)), config=config)

    assert len(results) == num_tasks
    assert max_running_tasks <= max_concurrency


@pytest.mark.asyncio
async def test_abatch_as_completed_concurrency() -> None:
    """Test that abatch_as_completed respects max_concurrency."""
    running_tasks = 0
    max_running_tasks = 0
    lock = asyncio.Lock()

    async def tracked_function(x: Any) -> str:
        nonlocal running_tasks, max_running_tasks
        async with lock:
            running_tasks += 1
            max_running_tasks = max(max_running_tasks, running_tasks)

        await asyncio.sleep(0.1)  # Simulate work

        async with lock:
            running_tasks -= 1

        return f"Completed {x}"

    runnable: Runnable = RunnableLambda(tracked_function)
    num_tasks = 10
    max_concurrency = 3

    config = RunnableConfig(max_concurrency=max_concurrency)
    results = []
    async for _idx, result in runnable.abatch_as_completed(
        list(range(num_tasks)), config=config
    ):
        results.append(result)

    assert len(results) == num_tasks
    assert max_running_tasks <= max_concurrency


def test_batch_concurrency() -> None:
    """Test that batch respects max_concurrency."""
    running_tasks = 0
    max_running_tasks = 0

    lock = Lock()

    def tracked_function(x: Any) -> str:
        nonlocal running_tasks, max_running_tasks
        with lock:
            running_tasks += 1
            max_running_tasks = max(max_running_tasks, running_tasks)

        time.sleep(0.1)  # Simulate work

        with lock:
            running_tasks -= 1

        return f"Completed {x}"

    runnable: Runnable = RunnableLambda(tracked_function)
    num_tasks = 10
    max_concurrency = 3

    config = RunnableConfig(max_concurrency=max_concurrency)
    results = runnable.batch(list(range(num_tasks)), config=config)

    assert len(results) == num_tasks
    assert max_running_tasks <= max_concurrency


def test_batch_as_completed_concurrency() -> None:
    """Test that batch_as_completed respects max_concurrency."""
    running_tasks = 0
    max_running_tasks = 0

    lock = Lock()

    def tracked_function(x: Any) -> str:
        nonlocal running_tasks, max_running_tasks
        with lock:
            running_tasks += 1
            max_running_tasks = max(max_running_tasks, running_tasks)

        time.sleep(0.1)  # Simulate work

        with lock:
            running_tasks -= 1

        return f"Completed {x}"

    runnable: Runnable = RunnableLambda(tracked_function)
    num_tasks = 10
    max_concurrency = 3

    config = RunnableConfig(max_concurrency=max_concurrency)
    results = []
    for _idx, result in runnable.batch_as_completed(
        list(range(num_tasks)), config=config
    ):
        results.append(result)

    assert len(results) == num_tasks
    assert max_running_tasks <= max_concurrency

```

---

## High-Level Overview

**Module Description:**
Test concurrency behavior of batch and async batch operations.

**Summary:**
- **Imports**: 9 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 4 function definitions

---

## Detailed Walkthrough

### Functions

#### `test_batch_concurrency()` (line 82)

Test that batch respects max_concurrency.

#### `test_batch_as_completed_concurrency()` (line 113)

Test that batch_as_completed respects max_concurrency.

#### `tracked_function(x)` (line 89)

#### `tracked_function(x)` (line 120)

### Dependencies

**Imported modules:**
- `asyncio`
- `langchain_core.runnables.RunnableConfig`
- `langchain_core.runnables.RunnableLambda`
- `langchain_core.runnables.base.Runnable`
- `pytest`
- `threading.Lock`
- `time`
- `typing.Any`
- `typing.TYPE_CHECKING`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/core/tests/unit_tests/runnables/test_concurrency.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
