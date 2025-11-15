# Documentation: test_flare.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_flare.py`
- **Type**: .py
- **Size**: 1665 bytes
- **Lines**: 52

## Original Source

```py
"""Tests for FlareChain.from_llm preserving supplied ChatOpenAI instance."""

from typing import cast

import pytest
from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever
from langchain_core.runnables import RunnableSequence

from langchain_classic.chains.flare.base import FlareChain


class _EmptyRetriever(BaseRetriever):
    """Minimal no-op retriever used only for constructing FlareChain in tests."""

    def _get_relevant_documents(self, query: str) -> list[Document]:  # type: ignore[override]
        del query  # mark used
        return []

    async def _aget_relevant_documents(self, query: str) -> list[Document]:  # type: ignore[override]
        del query  # mark used
        return []


def test_from_llm_rejects_non_chatopenai() -> None:
    class Dummy:
        pass

    with pytest.raises(TypeError):
        FlareChain.from_llm(Dummy())  # type: ignore[arg-type]


@pytest.mark.requires("langchain_openai")
def test_from_llm_uses_supplied_chatopenai(monkeypatch: pytest.MonkeyPatch) -> None:
    try:
        from langchain_openai import ChatOpenAI
    except ImportError:  # pragma: no cover
        pytest.skip("langchain-openai not installed")

    # Provide dummy API key to satisfy constructor env validation.
    monkeypatch.setenv("OPENAI_API_KEY", "TEST")

    supplied = ChatOpenAI(temperature=0.51, logprobs=True, max_completion_tokens=21)
    chain = FlareChain.from_llm(
        supplied,
        max_generation_len=32,
        retriever=_EmptyRetriever(),
    )

    llm_in_chain = cast("RunnableSequence", chain.question_generator_chain).steps[1]
    assert llm_in_chain is supplied

```

## Overview

This is a Python source file: `test_flare.py`

- Contains class definitions
- Contains function definitions
- Imports external modules
- Uses asynchronous programming

### Module Documentation

Tests for FlareChain.from_llm preserving supplied ChatOpenAI instance.

## Detailed Analysis

### Classes

#### `_EmptyRetriever`
- Inherits from: `BaseRetriever`

### Functions

#### `test_from_llm_rejects_non_chatopenai()`
- Returns: `None`

#### `test_from_llm_uses_supplied_chatopenai(monkeypatch: pytest.MonkeyPatch)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
