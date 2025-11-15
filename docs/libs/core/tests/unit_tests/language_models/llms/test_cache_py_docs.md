# Documentation: libs/core/tests/unit_tests/language_models/llms/test_cache.py

## File Metadata
- **Path**: `libs/core/tests/unit_tests/language_models/llms/test_cache.py`
- **Type**: .py
- **Size**: 3834 bytes (3.74 KB)
- **Lines**: 112
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from typing import Any

from typing_extensions import override

from langchain_core.caches import RETURN_VAL_TYPE, BaseCache
from langchain_core.globals import set_llm_cache
from langchain_core.language_models import FakeListLLM


class InMemoryCache(BaseCache):
    """In-memory cache used for testing purposes."""

    def __init__(self) -> None:
        """Initialize with empty cache."""
        self._cache: dict[tuple[str, str], RETURN_VAL_TYPE] = {}

    def lookup(self, prompt: str, llm_string: str) -> RETURN_VAL_TYPE | None:
        """Look up based on `prompt` and `llm_string`."""
        return self._cache.get((prompt, llm_string), None)

    def update(self, prompt: str, llm_string: str, return_val: RETURN_VAL_TYPE) -> None:
        """Update cache based on `prompt` and `llm_string`."""
        self._cache[prompt, llm_string] = return_val

    @override
    def clear(self, **kwargs: Any) -> None:
        """Clear cache."""
        self._cache = {}


async def test_local_cache_generate_async() -> None:
    global_cache = InMemoryCache()
    local_cache = InMemoryCache()
    try:
        set_llm_cache(global_cache)
        llm = FakeListLLM(cache=local_cache, responses=["foo", "bar"])
        output = await llm.agenerate(["foo"])
        assert output.generations[0][0].text == "foo"
        output = await llm.agenerate(["foo"])
        assert output.generations[0][0].text == "foo"
        assert global_cache._cache == {}
        assert len(local_cache._cache) == 1
    finally:
        set_llm_cache(None)


def test_local_cache_generate_sync() -> None:
    global_cache = InMemoryCache()
    local_cache = InMemoryCache()
    try:
        set_llm_cache(global_cache)
        llm = FakeListLLM(cache=local_cache, responses=["foo", "bar"])
        output = llm.generate(["foo"])
        assert output.generations[0][0].text == "foo"
        output = llm.generate(["foo"])
        assert output.generations[0][0].text == "foo"
        assert global_cache._cache == {}
        assert len(local_cache._cache) == 1
    finally:
        set_llm_cache(None)


class InMemoryCacheBad(BaseCache):
    """In-memory cache used for testing purposes."""

    def __init__(self) -> None:
        """Initialize with empty cache."""
        self._cache: dict[tuple[str, str], RETURN_VAL_TYPE] = {}

    def lookup(self, prompt: str, llm_string: str) -> RETURN_VAL_TYPE | None:
        """Look up based on `prompt` and `llm_string`."""
        msg = "This code should not be triggered"
        raise NotImplementedError(msg)

    def update(self, prompt: str, llm_string: str, return_val: RETURN_VAL_TYPE) -> None:
        """Update cache based on `prompt` and `llm_string`."""
        msg = "This code should not be triggered"
        raise NotImplementedError(msg)

    @override
    def clear(self, **kwargs: Any) -> None:
        """Clear cache."""
        self._cache = {}


def test_no_cache_generate_sync() -> None:
    global_cache = InMemoryCacheBad()
    try:
        set_llm_cache(global_cache)
        llm = FakeListLLM(cache=False, responses=["foo", "bar"])
        output = llm.generate(["foo"])
        assert output.generations[0][0].text == "foo"
        output = llm.generate(["foo"])
        assert output.generations[0][0].text == "bar"
        assert global_cache._cache == {}
    finally:
        set_llm_cache(None)


async def test_no_cache_generate_async() -> None:
    global_cache = InMemoryCacheBad()
    try:
        set_llm_cache(global_cache)
        llm = FakeListLLM(cache=False, responses=["foo", "bar"])
        output = await llm.agenerate(["foo"])
        assert output.generations[0][0].text == "foo"
        output = await llm.agenerate(["foo"])
        assert output.generations[0][0].text == "bar"
        assert global_cache._cache == {}
    finally:
        set_llm_cache(None)

```

---

## High-Level Overview

**Module Description:**
In-memory cache used for testing purposes.

**Summary:**
- **Imports**: 6 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 10 function definitions

---

## Detailed Walkthrough

### Classes

#### `InMemoryCache` (line 10)

In-memory cache used for testing purposes.

**Methods**: `__init__`, `lookup`, `update`, `clear`

#### `InMemoryCacheBad` (line 63)

In-memory cache used for testing purposes.

**Methods**: `__init__`, `lookup`, `update`, `clear`

### Functions

#### `test_local_cache_generate_sync()` (line 47)

#### `test_no_cache_generate_sync()` (line 86)

#### `__init__(self)` (line 13)

Initialize with empty cache.

#### `lookup(self, prompt, llm_string)` (line 17)

Look up based on `prompt` and `llm_string`.

#### `update(self, prompt, llm_string, return_val)` (line 21)

Update cache based on `prompt` and `llm_string`.

#### `clear(self)` (line 26)

Clear cache.

#### `__init__(self)` (line 66)

Initialize with empty cache.

#### `lookup(self, prompt, llm_string)` (line 70)

Look up based on `prompt` and `llm_string`.

#### `update(self, prompt, llm_string, return_val)` (line 75)

Update cache based on `prompt` and `llm_string`.

#### `clear(self)` (line 81)

Clear cache.

### Dependencies

**Imported modules:**
- `langchain_core.caches.BaseCache`
- `langchain_core.caches.RETURN_VAL_TYPE`
- `langchain_core.globals.set_llm_cache`
- `langchain_core.language_models.FakeListLLM`
- `typing.Any`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/core/tests/unit_tests/language_models/llms/test_cache.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
