# Documentation: libs/langchain/langchain_classic/chains/router/embedding_router.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/chains/router/embedding_router.py`
- **Type**: .py
- **Size**: 3150 bytes (3.08 KB)
- **Lines**: 94
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from langchain_core.callbacks import (
    AsyncCallbackManagerForChainRun,
    CallbackManagerForChainRun,
)
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.vectorstores import VectorStore
from pydantic import ConfigDict
from typing_extensions import override

from langchain_classic.chains.router.base import RouterChain


class EmbeddingRouterChain(RouterChain):
    """Chain that uses embeddings to route between options."""

    vectorstore: VectorStore
    routing_keys: list[str] = ["query"]

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        extra="forbid",
    )

    @property
    def input_keys(self) -> list[str]:
        """Will be whatever keys the LLM chain prompt expects."""
        return self.routing_keys

    @override
    def _call(
        self,
        inputs: dict[str, Any],
        run_manager: CallbackManagerForChainRun | None = None,
    ) -> dict[str, Any]:
        _input = ", ".join([inputs[k] for k in self.routing_keys])
        results = self.vectorstore.similarity_search(_input, k=1)
        return {"next_inputs": inputs, "destination": results[0].metadata["name"]}

    @override
    async def _acall(
        self,
        inputs: dict[str, Any],
        run_manager: AsyncCallbackManagerForChainRun | None = None,
    ) -> dict[str, Any]:
        _input = ", ".join([inputs[k] for k in self.routing_keys])
        results = await self.vectorstore.asimilarity_search(_input, k=1)
        return {"next_inputs": inputs, "destination": results[0].metadata["name"]}

    @classmethod
    def from_names_and_descriptions(
        cls,
        names_and_descriptions: Sequence[tuple[str, Sequence[str]]],
        vectorstore_cls: type[VectorStore],
        embeddings: Embeddings,
        **kwargs: Any,
    ) -> EmbeddingRouterChain:
        """Convenience constructor."""
        documents = []
        for name, descriptions in names_and_descriptions:
            documents.extend(
                [
                    Document(page_content=description, metadata={"name": name})
                    for description in descriptions
                ]
            )
        vectorstore = vectorstore_cls.from_documents(documents, embeddings)
        return cls(vectorstore=vectorstore, **kwargs)

    @classmethod
    async def afrom_names_and_descriptions(
        cls,
        names_and_descriptions: Sequence[tuple[str, Sequence[str]]],
        vectorstore_cls: type[VectorStore],
        embeddings: Embeddings,
        **kwargs: Any,
    ) -> EmbeddingRouterChain:
        """Convenience constructor."""
        documents = []
        documents.extend(
            [
                Document(page_content=description, metadata={"name": name})
                for name, descriptions in names_and_descriptions
                for description in descriptions
            ]
        )
        vectorstore = await vectorstore_cls.afrom_documents(documents, embeddings)
        return cls(vectorstore=vectorstore, **kwargs)

```

---

## High-Level Overview

**Module Description:**
Chain that uses embeddings to route between options.

**Summary:**
- **Imports**: 11 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 3 function definitions

---

## Detailed Walkthrough

### Classes

#### `EmbeddingRouterChain` (line 19)

Chain that uses embeddings to route between options.

**Methods**: `input_keys`, `_call`, `from_names_and_descriptions`

### Functions

#### `input_keys(self)` (line 31)

Will be whatever keys the LLM chain prompt expects.

#### `_call(self, inputs, run_manager)` (line 36)

#### `from_names_and_descriptions(cls, names_and_descriptions, vectorstore_cls, embeddings)` (line 56)

Convenience constructor.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `collections.abc.Sequence`
- `langchain_classic.chains.router.base.RouterChain`
- `langchain_core.callbacks.AsyncCallbackManagerForChainRun`
- `langchain_core.callbacks.CallbackManagerForChainRun`
- `langchain_core.documents.Document`
- `langchain_core.embeddings.Embeddings`
- `langchain_core.vectorstores.VectorStore`
- `pydantic.ConfigDict`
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

Look for tests in: `libs/langchain/langchain_classic/chains/router/embedding_router_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
