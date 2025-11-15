# File Documentation: libs/partners/anthropic/tests/integration_tests/test_llms.py

## File Metadata

- **Path**: `libs/partners/anthropic/tests/integration_tests/test_llms.py`
- **Filename**: `test_llms.py`
- **Extension**: `.py`
- **Size**: 2,464 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/anthropic/tests/integration_tests/test_llms.py`.

## Original Source

```py
"""Test Anthropic API wrapper."""

from collections.abc import Generator

import pytest
from langchain_core.callbacks import CallbackManager
from langchain_core.outputs import LLMResult

from langchain_anthropic import AnthropicLLM
from tests.unit_tests._utils import FakeCallbackHandler

MODEL = "claude-sonnet-4-5-20250929"


@pytest.mark.requires("anthropic")
def test_anthropic_model_name_param() -> None:
    llm = AnthropicLLM(model_name="foo")
    assert llm.model == "foo"


@pytest.mark.requires("anthropic")
def test_anthropic_model_param() -> None:
    llm = AnthropicLLM(model="foo")  # type: ignore[call-arg]
    assert llm.model == "foo"


def test_anthropic_call() -> None:
    """Test valid call to anthropic."""
    llm = AnthropicLLM(model=MODEL)  # type: ignore[call-arg]
    output = llm.invoke("Say foo:")
    assert isinstance(output, str)


def test_anthropic_streaming() -> None:
    """Test streaming tokens from anthropic."""
    llm = AnthropicLLM(model=MODEL)  # type: ignore[call-arg]
    generator = llm.stream("I'm Pickle Rick")

    assert isinstance(generator, Generator)

    for token in generator:
        assert isinstance(token, str)


def test_anthropic_streaming_callback() -> None:
    """Test that streaming correctly invokes on_llm_new_token callback."""
    callback_handler = FakeCallbackHandler()
    callback_manager = CallbackManager([callback_handler])
    llm = AnthropicLLM(
        model=MODEL,  # type: ignore[call-arg]
        streaming=True,
        callbacks=callback_manager,
        verbose=True,
    )
    llm.invoke("Write me a sentence with 100 words.")
    assert callback_handler.llm_streams > 1


async def test_anthropic_async_generate() -> None:
    """Test async generate."""
    llm = AnthropicLLM(model=MODEL)  # type: ignore[call-arg]
    output = await llm.agenerate(["How many toes do dogs have?"])
    assert isinstance(output, LLMResult)


async def test_anthropic_async_streaming_callback() -> None:
    """Test that streaming correctly invokes on_llm_new_token callback."""
    callback_handler = FakeCallbackHandler()
    callback_manager = CallbackManager([callback_handler])
    llm = AnthropicLLM(
        model=MODEL,  # type: ignore[call-arg]
        streaming=True,
        callbacks=callback_manager,
        verbose=True,
    )
    result = await llm.agenerate(["How many toes do dogs have?"])
    assert callback_handler.llm_streams > 1
    assert isinstance(result, LLMResult)

```

## High-Level Overview

**File**: `libs/partners/anthropic/tests/integration_tests/test_llms.py`

This file contains 79 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Generator`
- `pytest`
- `langchain_core.callbacks import CallbackManager`
- `langchain_core.outputs import LLMResult`
- `langchain_anthropic import AnthropicLLM`
- `tests.unit_tests._utils import FakeCallbackHandler`

#### Functions

This file defines the following functions:

- `test_anthropic_model_name_param()`
- `test_anthropic_model_param()`
- `test_anthropic_call()`
- `test_anthropic_streaming()`
- `test_anthropic_streaming_callback()`

#### Documentation

This file contains 6 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/anthropic/tests/integration_tests/test_llms.py](../../../../../libs/partners/anthropic/tests/integration_tests/test_llms.py)
- **Keyword Index**: [test_llms.py_kw.md](./test_llms.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

