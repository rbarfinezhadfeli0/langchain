# File Documentation: libs/langchain/tests/unit_tests/chains/test_flare.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_flare.py`
- **Filename**: `test_flare.py`
- **Extension**: `.py`
- **Size**: 1,665 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/chains/test_flare.py`.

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

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/chains/test_flare.py`

This file contains 52 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import cast`
- `pytest`
- `langchain_core.documents import Document`
- `langchain_core.retrievers import BaseRetriever`
- `langchain_core.runnables import RunnableSequence`
- `langchain_classic.chains.flare.base import FlareChain`

#### Classes

This file defines the following classes:

- `_EmptyRetriever`

#### Functions

This file defines the following functions:

- `test_from_llm_rejects_non_chatopenai()`
- `test_from_llm_uses_supplied_chatopenai(monkeypatch: pytest.MonkeyPatch)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/chains/test_flare.py](../../../../../libs/langchain/tests/unit_tests/chains/test_flare.py)
- **Keyword Index**: [test_flare.py_kw.md](./test_flare.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

