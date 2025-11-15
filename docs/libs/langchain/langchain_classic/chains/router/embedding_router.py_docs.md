# File Documentation: libs/langchain/langchain_classic/chains/router/embedding_router.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/router/embedding_router.py`
- **Filename**: `embedding_router.py`
- **Extension**: `.py`
- **Size**: 3,150 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/router/embedding_router.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/router/embedding_router.py`

This file contains 94 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `collections.abc import Sequence`
- `typing import Any`
- `langchain_core.callbacks import (`
- `langchain_core.documents import Document`
- `langchain_core.embeddings import Embeddings`
- `langchain_core.vectorstores import VectorStore`
- `pydantic import ConfigDict`
- `typing_extensions import override`
- `langchain_classic.chains.router.base import RouterChain`

#### Classes

This file defines the following classes:

- `EmbeddingRouterChain`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/router/embedding_router.py](../../../../../libs/langchain/langchain_classic/chains/router/embedding_router.py)
- **Keyword Index**: [embedding_router.py_kw.md](./embedding_router.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

