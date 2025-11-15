# File Documentation: libs/core/tests/benchmarks/test_async_callbacks.py

## File Metadata

- **Path**: `libs/core/tests/benchmarks/test_async_callbacks.py`
- **Filename**: `test_async_callbacks.py`
- **Extension**: `.py`
- **Size**: 1,761 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/benchmarks/test_async_callbacks.py`.

## Original Source

```py
import asyncio
from itertools import cycle
from typing import Any
from uuid import UUID

import pytest
from pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import-untyped]
from typing_extensions import override

from langchain_core.callbacks.base import AsyncCallbackHandler
from langchain_core.language_models import GenericFakeChatModel
from langchain_core.messages import AIMessage, BaseMessage
from langchain_core.outputs import ChatGenerationChunk, GenerationChunk


class MyCustomAsyncHandler(AsyncCallbackHandler):
    @override
    async def on_chat_model_start(
        self,
        serialized: dict[str, Any],
        messages: list[list[BaseMessage]],
        *,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        tags: list[str] | None = None,
        metadata: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> Any:
        # Do nothing
        # Required to implement since this is an abstract method
        pass

    @override
    async def on_llm_new_token(
        self,
        token: str,
        *,
        chunk: GenerationChunk | ChatGenerationChunk | None = None,
        run_id: UUID,
        parent_run_id: UUID | None = None,
        tags: list[str] | None = None,
        **kwargs: Any,
    ) -> None:
        await asyncio.sleep(0)


@pytest.mark.benchmark
async def test_async_callbacks_in_sync(benchmark: BenchmarkFixture) -> None:
    infinite_cycle = cycle([AIMessage(content=" ".join(["hello", "goodbye"] * 5))])
    model = GenericFakeChatModel(messages=infinite_cycle)

    @benchmark  # type: ignore[misc]
    def sync_callbacks() -> None:
        for _ in range(5):
            for _ in model.stream("meow", {"callbacks": [MyCustomAsyncHandler()]}):
                pass

```

## High-Level Overview

**File**: `libs/core/tests/benchmarks/test_async_callbacks.py`

This file contains 57 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `asyncio`
- `itertools import cycle`
- `typing import Any`
- `uuid import UUID`
- `pytest`
- `pytest_benchmark.fixture import BenchmarkFixture  # type: ignore[import-untyped]`
- `typing_extensions import override`
- `langchain_core.callbacks.base import AsyncCallbackHandler`
- `langchain_core.language_models import GenericFakeChatModel`
- `langchain_core.messages import AIMessage, BaseMessage`
- `langchain_core.outputs import ChatGenerationChunk, GenerationChunk`

#### Classes

This file defines the following classes:

- `MyCustomAsyncHandler`

## Related Files

- **Source**: [libs/core/tests/benchmarks/test_async_callbacks.py](../../../../libs/core/tests/benchmarks/test_async_callbacks.py)
- **Keyword Index**: [test_async_callbacks.py_kw.md](./test_async_callbacks.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

