# Documentation: libs/langchain/langchain_classic/chains/mapreduce.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/chains/mapreduce.py`
- **Type**: .py
- **Size**: 4066 bytes (3.97 KB)
- **Lines**: 118
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Map-reduce chain.

Splits up a document, sends the smaller parts to the LLM with one prompt,
then combines the results with another one.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from langchain_core._api import deprecated
from langchain_core.callbacks import CallbackManagerForChainRun, Callbacks
from langchain_core.documents import Document
from langchain_core.language_models import BaseLanguageModel
from langchain_core.prompts import BasePromptTemplate
from langchain_text_splitters import TextSplitter
from pydantic import ConfigDict

from langchain_classic.chains import ReduceDocumentsChain
from langchain_classic.chains.base import Chain
from langchain_classic.chains.combine_documents.base import BaseCombineDocumentsChain
from langchain_classic.chains.combine_documents.map_reduce import (
    MapReduceDocumentsChain,
)
from langchain_classic.chains.combine_documents.stuff import StuffDocumentsChain
from langchain_classic.chains.llm import LLMChain


@deprecated(
    since="0.2.13",
    removal="1.0",
    message=(
        "Refer to migration guide here for a recommended implementation using "
        "LangGraph: https://python.langchain.com/docs/versions/migrating_chains/map_reduce_chain/"
        ". See also LangGraph guides for map-reduce: "
        "https://langchain-ai.github.io/langgraph/how-tos/map-reduce/."
    ),
)
class MapReduceChain(Chain):
    """Map-reduce chain."""

    combine_documents_chain: BaseCombineDocumentsChain
    """Chain to use to combine documents."""
    text_splitter: TextSplitter
    """Text splitter to use."""
    input_key: str = "input_text"
    output_key: str = "output_text"

    @classmethod
    def from_params(
        cls,
        llm: BaseLanguageModel,
        prompt: BasePromptTemplate,
        text_splitter: TextSplitter,
        callbacks: Callbacks = None,
        combine_chain_kwargs: Mapping[str, Any] | None = None,
        reduce_chain_kwargs: Mapping[str, Any] | None = None,
        **kwargs: Any,
    ) -> MapReduceChain:
        """Construct a map-reduce chain that uses the chain for map and reduce."""
        llm_chain = LLMChain(llm=llm, prompt=prompt, callbacks=callbacks)
        stuff_chain = StuffDocumentsChain(
            llm_chain=llm_chain,
            callbacks=callbacks,
            **(reduce_chain_kwargs if reduce_chain_kwargs else {}),
        )
        reduce_documents_chain = ReduceDocumentsChain(
            combine_documents_chain=stuff_chain,
        )
        combine_documents_chain = MapReduceDocumentsChain(
            llm_chain=llm_chain,
            reduce_documents_chain=reduce_documents_chain,
            callbacks=callbacks,
            **(combine_chain_kwargs if combine_chain_kwargs else {}),
        )
        return cls(
            combine_documents_chain=combine_documents_chain,
            text_splitter=text_splitter,
            callbacks=callbacks,
            **kwargs,
        )

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        extra="forbid",
    )

    @property
    def input_keys(self) -> list[str]:
        """Expect input key."""
        return [self.input_key]

    @property
    def output_keys(self) -> list[str]:
        """Return output key."""
        return [self.output_key]

    def _call(
        self,
        inputs: dict[str, str],
        run_manager: CallbackManagerForChainRun | None = None,
    ) -> dict[str, str]:
        _run_manager = run_manager or CallbackManagerForChainRun.get_noop_manager()
        # Split the larger text into smaller chunks.
        doc_text = inputs.pop(self.input_key)
        texts = self.text_splitter.split_text(doc_text)
        docs = [Document(page_content=text) for text in texts]
        _inputs: dict[str, Any] = {
            **inputs,
            self.combine_documents_chain.input_key: docs,
        }
        outputs = self.combine_documents_chain.run(
            _inputs,
            callbacks=_run_manager.get_child(),
        )
        return {self.output_key: outputs}

```

---

## High-Level Overview

**Module Description:**
Map-reduce chain.

Splits up a document, sends the smaller parts to the LLM with one prompt,
then combines the results with another one.


**Summary:**
- **Imports**: 17 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 4 function definitions

---

## Detailed Walkthrough

### Classes

#### `MapReduceChain` (line 40)

Map-reduce chain.

**Methods**: `from_params`, `input_keys`, `output_keys`, `_call`

### Functions

#### `from_params(cls, llm, prompt, text_splitter, callbacks, combine_chain_kwargs, reduce_chain_kwargs)` (line 51)

Construct a map-reduce chain that uses the chain for map and reduce.

#### `input_keys(self)` (line 90)

Expect input key.

#### `output_keys(self)` (line 95)

Return output key.

#### `_call(self, inputs, run_manager)` (line 99)

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `collections.abc.Mapping`
- `langchain_classic.chains.ReduceDocumentsChain`
- `langchain_classic.chains.base.Chain`
- `langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain`
- `langchain_classic.chains.combine_documents.map_reduce.MapReduceDocumentsChain`
- `langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain`
- `langchain_classic.chains.llm.LLMChain`
- `langchain_core._api.deprecated`
- `langchain_core.callbacks.CallbackManagerForChainRun`
- `langchain_core.callbacks.Callbacks`
- `langchain_core.documents.Document`
- `langchain_core.language_models.BaseLanguageModel`
- `langchain_core.prompts.BasePromptTemplate`
- `langchain_text_splitters.TextSplitter`
- `pydantic.ConfigDict`
- `typing.Any`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/chains/mapreduce_test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
