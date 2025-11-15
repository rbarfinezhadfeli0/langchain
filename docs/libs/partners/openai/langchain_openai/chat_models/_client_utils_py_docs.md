# Documentation: libs/partners/openai/langchain_openai/chat_models/_client_utils.py

## File Metadata
- **Path**: `libs/partners/openai/langchain_openai/chat_models/_client_utils.py`
- **Type**: .py
- **Size**: 4013 bytes (3.92 KB)
- **Lines**: 143
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""Helpers for creating OpenAI API clients.

This module allows for the caching of httpx clients to avoid creating new instances
for each instance of ChatOpenAI.

Logic is largely replicated from openai._base_client.
"""

from __future__ import annotations

import asyncio
import inspect
import os
from collections.abc import Awaitable, Callable
from functools import lru_cache
from typing import Any, cast

import openai
from pydantic import SecretStr


class _SyncHttpxClientWrapper(openai.DefaultHttpxClient):
    """Borrowed from openai._base_client."""

    def __del__(self) -> None:
        if self.is_closed:
            return

        try:
            self.close()
        except Exception:  # noqa: S110
            pass


class _AsyncHttpxClientWrapper(openai.DefaultAsyncHttpxClient):
    """Borrowed from openai._base_client."""

    def __del__(self) -> None:
        if self.is_closed:
            return

        try:
            # TODO(someday): support non asyncio runtimes here
            asyncio.get_running_loop().create_task(self.aclose())
        except Exception:  # noqa: S110
            pass


def _build_sync_httpx_client(
    base_url: str | None, timeout: Any
) -> _SyncHttpxClientWrapper:
    return _SyncHttpxClientWrapper(
        base_url=base_url
        or os.environ.get("OPENAI_BASE_URL")
        or "https://api.openai.com/v1",
        timeout=timeout,
    )


def _build_async_httpx_client(
    base_url: str | None, timeout: Any
) -> _AsyncHttpxClientWrapper:
    return _AsyncHttpxClientWrapper(
        base_url=base_url
        or os.environ.get("OPENAI_BASE_URL")
        or "https://api.openai.com/v1",
        timeout=timeout,
    )


@lru_cache
def _cached_sync_httpx_client(
    base_url: str | None, timeout: Any
) -> _SyncHttpxClientWrapper:
    return _build_sync_httpx_client(base_url, timeout)


@lru_cache
def _cached_async_httpx_client(
    base_url: str | None, timeout: Any
) -> _AsyncHttpxClientWrapper:
    return _build_async_httpx_client(base_url, timeout)


def _get_default_httpx_client(
    base_url: str | None, timeout: Any
) -> _SyncHttpxClientWrapper:
    """Get default httpx client.

    Uses cached client unless timeout is `httpx.Timeout`, which is not hashable.
    """
    try:
        hash(timeout)
    except TypeError:
        return _build_sync_httpx_client(base_url, timeout)
    else:
        return _cached_sync_httpx_client(base_url, timeout)


def _get_default_async_httpx_client(
    base_url: str | None, timeout: Any
) -> _AsyncHttpxClientWrapper:
    """Get default httpx client.

    Uses cached client unless timeout is `httpx.Timeout`, which is not hashable.
    """
    try:
        hash(timeout)
    except TypeError:
        return _build_async_httpx_client(base_url, timeout)
    else:
        return _cached_async_httpx_client(base_url, timeout)


def _resolve_sync_and_async_api_keys(
    api_key: SecretStr | Callable[[], str] | Callable[[], Awaitable[str]],
) -> tuple[str | None | Callable[[], str], str | Callable[[], Awaitable[str]]]:
    """Resolve sync and async API key values.

    Because OpenAI and AsyncOpenAI clients support either sync or async callables for
    the API key, we need to resolve separate values here.
    """
    if isinstance(api_key, SecretStr):
        sync_api_key_value: str | None | Callable[[], str] = api_key.get_secret_value()
        async_api_key_value: str | Callable[[], Awaitable[str]] = (
            api_key.get_secret_value()
        )
    elif callable(api_key):
        if inspect.iscoroutinefunction(api_key):
            async_api_key_value = api_key
            sync_api_key_value = None
        else:
            sync_api_key_value = cast(Callable, api_key)

            async def async_api_key_wrapper() -> str:
                return await asyncio.get_event_loop().run_in_executor(
                    None, cast(Callable, api_key)
                )

            async_api_key_value = async_api_key_wrapper

    return sync_api_key_value, async_api_key_value

```

---

## High-Level Overview

**Module Description:**
Helpers for creating OpenAI API clients.

This module allows for the caching of httpx clients to avoid creating new instances
for each instance of ChatOpenAI.

Logic is largely replicated from openai._base_client.


**Summary:**
- **Imports**: 11 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 9 function definitions

---

## Detailed Walkthrough

### Classes

#### `_SyncHttpxClientWrapper` (line 22)

Borrowed from openai._base_client.

**Methods**: `__del__`

#### `_AsyncHttpxClientWrapper` (line 35)

Borrowed from openai._base_client.

**Methods**: `__del__`

### Functions

#### `_build_sync_httpx_client(base_url, timeout)` (line 49)

#### `_build_async_httpx_client(base_url, timeout)` (line 60)

#### `_cached_sync_httpx_client(base_url, timeout)` (line 72)

#### `_cached_async_httpx_client(base_url, timeout)` (line 79)

#### `_get_default_httpx_client(base_url, timeout)` (line 85)

Get default httpx client.

Uses cached client unless timeout is `httpx.Timeout`, which is not hashable.

#### `_get_default_async_httpx_client(base_url, timeout)` (line 100)

Get default httpx client.

Uses cached client unless timeout is `httpx.Timeout`, which is not hashable.

#### `_resolve_sync_and_async_api_keys(api_key)` (line 115)

Resolve sync and async API key values.

Because OpenAI and AsyncOpenAI clients support either sync or async callables for
the API key, we need to resolve separate values here.

#### `__del__(self)` (line 25)

#### `__del__(self)` (line 38)

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `asyncio`
- `collections.abc.Awaitable`
- `collections.abc.Callable`
- `functools.lru_cache`
- `inspect`
- `openai`
- `os`
- `pydantic.SecretStr`
- `typing.Any`
- `typing.cast`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/partners/openai/langchain_openai/chat_models/_client_utils_test.py` or `tests/` directory

---

## Security & Performance Notes

📝 **Note**: Contains TODO or FIXME comments

---

*Generated by World's Best Repo Book Generator v1.0.0*
