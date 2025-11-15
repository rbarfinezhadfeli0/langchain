# File Documentation: libs/langchain/tests/unit_tests/chains/test_hyde.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_hyde.py`
- **Filename**: `test_hyde.py`
- **Extension**: `.py`
- **Size**: 2,494 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/chains/test_hyde.py`.

## Original Source

```py
"""Test HyDE."""

from typing import Any

import numpy as np
from langchain_core.callbacks.manager import (
    AsyncCallbackManagerForLLMRun,
    CallbackManagerForLLMRun,
)
from langchain_core.embeddings import Embeddings
from langchain_core.language_models.llms import BaseLLM
from langchain_core.outputs import Generation, LLMResult
from typing_extensions import override

from langchain_classic.chains.hyde.base import HypotheticalDocumentEmbedder
from langchain_classic.chains.hyde.prompts import PROMPT_MAP


class FakeEmbeddings(Embeddings):
    """Fake embedding class for tests."""

    @override
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """Return random floats."""
        return [list(np.random.default_rng().uniform(0, 1, 10)) for _ in range(10)]

    @override
    def embed_query(self, text: str) -> list[float]:
        """Return random floats."""
        return list(np.random.default_rng().uniform(0, 1, 10))


class FakeLLM(BaseLLM):
    """Fake LLM wrapper for testing purposes."""

    n: int = 1

    @override
    def _generate(
        self,
        prompts: list[str],
        stop: list[str] | None = None,
        run_manager: CallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> LLMResult:
        return LLMResult(generations=[[Generation(text="foo") for _ in range(self.n)]])

    @override
    async def _agenerate(
        self,
        prompts: list[str],
        stop: list[str] | None = None,
        run_manager: AsyncCallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> LLMResult:
        return LLMResult(generations=[[Generation(text="foo") for _ in range(self.n)]])

    def get_num_tokens(self, text: str) -> int:
        """Return number of tokens."""
        return len(text.split())

    @property
    def _llm_type(self) -> str:
        """Return type of llm."""
        return "fake"


def test_hyde_from_llm() -> None:
    """Test loading HyDE from all prompts."""
    for key in PROMPT_MAP:
        embedding = HypotheticalDocumentEmbedder.from_llm(
            FakeLLM(),
            FakeEmbeddings(),
            key,
        )
        embedding.embed_query("foo")


def test_hyde_from_llm_with_multiple_n() -> None:
    """Test loading HyDE from all prompts."""
    for key in PROMPT_MAP:
        embedding = HypotheticalDocumentEmbedder.from_llm(
            FakeLLM(n=8),
            FakeEmbeddings(),
            key,
        )
        embedding.embed_query("foo")

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/chains/test_hyde.py`

This file contains 88 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import Any`
- `numpy as np`
- `langchain_core.callbacks.manager import (`
- `langchain_core.embeddings import Embeddings`
- `langchain_core.language_models.llms import BaseLLM`
- `langchain_core.outputs import Generation, LLMResult`
- `typing_extensions import override`
- `langchain_classic.chains.hyde.base import HypotheticalDocumentEmbedder`
- `langchain_classic.chains.hyde.prompts import PROMPT_MAP`

#### Classes

This file defines the following classes:

- `FakeEmbeddings`
- `FakeLLM`

#### Functions

This file defines the following functions:

- `test_hyde_from_llm()`
- `test_hyde_from_llm_with_multiple_n()`

#### Documentation

This file contains 7 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/chains/test_hyde.py](../../../../../libs/langchain/tests/unit_tests/chains/test_hyde.py)
- **Keyword Index**: [test_hyde.py_kw.md](./test_hyde.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

