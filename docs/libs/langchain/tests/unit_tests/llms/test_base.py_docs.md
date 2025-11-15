# File Documentation: libs/langchain/tests/unit_tests/llms/test_base.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/llms/test_base.py`
- **Filename**: `test_base.py`
- **Extension**: `.py`
- **Size**: 1,320 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/llms/test_base.py`.

## Original Source

```py
"""Test base LLM functionality."""

from langchain_core.caches import InMemoryCache
from langchain_core.outputs import Generation, LLMResult

from langchain_classic.globals import get_llm_cache, set_llm_cache
from langchain_classic.llms.base import __all__
from tests.unit_tests.llms.fake_llm import FakeLLM

EXPECTED_ALL = [
    "BaseLLM",
    "LLM",
    "BaseLanguageModel",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)


def test_caching() -> None:
    """Test caching behavior."""
    set_llm_cache(InMemoryCache())
    llm = FakeLLM()
    params = llm.dict()
    params["stop"] = None
    llm_string = str(sorted([(k, v) for k, v in params.items()]))
    cache = get_llm_cache()
    assert cache is not None
    cache.update("foo", llm_string, [Generation(text="fizz")])
    output = llm.generate(["foo", "bar", "foo"])
    expected_cache_output = [Generation(text="foo")]
    cache_output = cache.lookup("bar", llm_string)
    assert cache_output == expected_cache_output
    set_llm_cache(None)
    expected_generations = [
        [Generation(text="fizz")],
        [Generation(text="foo")],
        [Generation(text="fizz")],
    ]
    expected_output = LLMResult(
        generations=expected_generations,
        llm_output=None,
    )
    assert output == expected_output

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/llms/test_base.py`

This file contains 46 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.caches import InMemoryCache`
- `langchain_core.outputs import Generation, LLMResult`
- `langchain_classic.globals import get_llm_cache, set_llm_cache`
- `langchain_classic.llms.base import __all__`
- `tests.unit_tests.llms.fake_llm import FakeLLM`

#### Functions

This file defines the following functions:

- `test_all_imports()`
- `test_caching()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/llms/test_base.py](../../../../../libs/langchain/tests/unit_tests/llms/test_base.py)
- **Keyword Index**: [test_base.py_kw.md](./test_base.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

