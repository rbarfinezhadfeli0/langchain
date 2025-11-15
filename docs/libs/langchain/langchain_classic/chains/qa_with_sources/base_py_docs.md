# Documentation: libs/langchain/langchain_classic/chains/qa_with_sources/base.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/chains/qa_with_sources/base.py`
- **Type**: .py
- **Size**: 8516 bytes (8.32 KB)
- **Lines**: 260
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Question answering with sources over documents."""

from __future__ import annotations

import inspect
import re
from abc import ABC, abstractmethod
from typing import Any

from langchain_core._api import deprecated
from langchain_core.callbacks import (
    AsyncCallbackManagerForChainRun,
    CallbackManagerForChainRun,
)
from langchain_core.documents import Document
from langchain_core.language_models import BaseLanguageModel
from langchain_core.prompts import BasePromptTemplate
from pydantic import ConfigDict, model_validator
from typing_extensions import override

from langchain_classic.chains import ReduceDocumentsChain
from langchain_classic.chains.base import Chain
from langchain_classic.chains.combine_documents.base import BaseCombineDocumentsChain
from langchain_classic.chains.combine_documents.map_reduce import (
    MapReduceDocumentsChain,
)
from langchain_classic.chains.combine_documents.stuff import StuffDocumentsChain
from langchain_classic.chains.llm import LLMChain
from langchain_classic.chains.qa_with_sources.loading import load_qa_with_sources_chain
from langchain_classic.chains.qa_with_sources.map_reduce_prompt import (
    COMBINE_PROMPT,
    EXAMPLE_PROMPT,
    QUESTION_PROMPT,
)


@deprecated(
    since="0.2.13",
    removal="1.0",
    message=(
        "This class is deprecated. Refer to this guide on retrieval and question "
        "answering with sources: "
        "https://python.langchain.com/docs/how_to/qa_sources/"
    ),
)
class BaseQAWithSourcesChain(Chain, ABC):
    """Question answering chain with sources over documents."""

    combine_documents_chain: BaseCombineDocumentsChain
    """Chain to use to combine documents."""
    question_key: str = "question"
    input_docs_key: str = "docs"
    answer_key: str = "answer"
    sources_answer_key: str = "sources"
    return_source_documents: bool = False
    """Return the source documents."""

    @classmethod
    def from_llm(
        cls,
        llm: BaseLanguageModel,
        document_prompt: BasePromptTemplate = EXAMPLE_PROMPT,
        question_prompt: BasePromptTemplate = QUESTION_PROMPT,
        combine_prompt: BasePromptTemplate = COMBINE_PROMPT,
        **kwargs: Any,
    ) -> BaseQAWithSourcesChain:
        """Construct the chain from an LLM."""
        llm_question_chain = LLMChain(llm=llm, prompt=question_prompt)
        llm_combine_chain = LLMChain(llm=llm, prompt=combine_prompt)
        combine_results_chain = StuffDocumentsChain(
            llm_chain=llm_combine_chain,
            document_prompt=document_prompt,
            document_variable_name="summaries",
        )
        reduce_documents_chain = ReduceDocumentsChain(
            combine_documents_chain=combine_results_chain,
        )
        combine_documents_chain = MapReduceDocumentsChain(
            llm_chain=llm_question_chain,
            reduce_documents_chain=reduce_documents_chain,
            document_variable_name="context",
        )
        return cls(
            combine_documents_chain=combine_documents_chain,
            **kwargs,
        )

    @classmethod
    def from_chain_type(
        cls,
        llm: BaseLanguageModel,
        chain_type: str = "stuff",
        chain_type_kwargs: dict | None = None,
        **kwargs: Any,
    ) -> BaseQAWithSourcesChain:
        """Load chain from chain type."""
        _chain_kwargs = chain_type_kwargs or {}
        combine_documents_chain = load_qa_with_sources_chain(
            llm,
            chain_type=chain_type,
            **_chain_kwargs,
        )
        return cls(combine_documents_chain=combine_documents_chain, **kwargs)

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        extra="forbid",
    )

    @property
    def input_keys(self) -> list[str]:
        """Expect input key."""
        return [self.question_key]

    @property
    def output_keys(self) -> list[str]:
        """Return output key."""
        _output_keys = [self.answer_key, self.sources_answer_key]
        if self.return_source_documents:
            _output_keys = [*_output_keys, "source_documents"]
        return _output_keys

    @model_validator(mode="before")
    @classmethod
    def validate_naming(cls, values: dict) -> Any:
        """Fix backwards compatibility in naming."""
        if "combine_document_chain" in values:
            values["combine_documents_chain"] = values.pop("combine_document_chain")
        return values

    def _split_sources(self, answer: str) -> tuple[str, str]:
        """Split sources from answer."""
        if re.search(r"SOURCES?:", answer, re.IGNORECASE):
            answer, sources = re.split(
                r"SOURCES?:|QUESTION:\s",
                answer,
                flags=re.IGNORECASE,
            )[:2]
            sources = re.split(r"\n", sources)[0].strip()
        else:
            sources = ""
        return answer, sources

    @abstractmethod
    def _get_docs(
        self,
        inputs: dict[str, Any],
        *,
        run_manager: CallbackManagerForChainRun,
    ) -> list[Document]:
        """Get docs to run questioning over."""

    def _call(
        self,
        inputs: dict[str, Any],
        run_manager: CallbackManagerForChainRun | None = None,
    ) -> dict[str, str]:
        _run_manager = run_manager or CallbackManagerForChainRun.get_noop_manager()
        accepts_run_manager = (
            "run_manager" in inspect.signature(self._get_docs).parameters
        )
        if accepts_run_manager:
            docs = self._get_docs(inputs, run_manager=_run_manager)
        else:
            docs = self._get_docs(inputs)  # type: ignore[call-arg]

        answer = self.combine_documents_chain.run(
            input_documents=docs,
            callbacks=_run_manager.get_child(),
            **inputs,
        )
        answer, sources = self._split_sources(answer)
        result: dict[str, Any] = {
            self.answer_key: answer,
            self.sources_answer_key: sources,
        }
        if self.return_source_documents:
            result["source_documents"] = docs
        return result

    @abstractmethod
    async def _aget_docs(
        self,
        inputs: dict[str, Any],
        *,
        run_manager: AsyncCallbackManagerForChainRun,
    ) -> list[Document]:
        """Get docs to run questioning over."""

    async def _acall(
        self,
        inputs: dict[str, Any],
        run_manager: AsyncCallbackManagerForChainRun | None = None,
    ) -> dict[str, Any]:
        _run_manager = run_manager or AsyncCallbackManagerForChainRun.get_noop_manager()
        accepts_run_manager = (
            "run_manager" in inspect.signature(self._aget_docs).parameters
        )
        if accepts_run_manager:
            docs = await self._aget_docs(inputs, run_manager=_run_manager)
        else:
            docs = await self._aget_docs(inputs)  # type: ignore[call-arg]
        answer = await self.combine_documents_chain.arun(
            input_documents=docs,
            callbacks=_run_manager.get_child(),
            **inputs,
        )
        answer, sources = self._split_sources(answer)
        result: dict[str, Any] = {
            self.answer_key: answer,
            self.sources_answer_key: sources,
        }
        if self.return_source_documents:
            result["source_documents"] = docs
        return result


@deprecated(
    since="0.2.13",
    removal="1.0",
    message=(
        "This class is deprecated. Refer to this guide on retrieval and question "
        "answering with sources: "
        "https://python.langchain.com/docs/how_to/qa_sources/"
    ),
)
class QAWithSourcesChain(BaseQAWithSourcesChain):
    """Question answering with sources over documents."""

    input_docs_key: str = "docs"

    @property
    def input_keys(self) -> list[str]:
        """Expect input key."""
        return [self.input_docs_key, self.question_key]

    @override
    def _get_docs(
        self,
        inputs: dict[str, Any],
        *,
        run_manager: CallbackManagerForChainRun,
    ) -> list[Document]:
        """Get docs to run questioning over."""
        return inputs.pop(self.input_docs_key)

    @override
    async def _aget_docs(
        self,
        inputs: dict[str, Any],
        *,
        run_manager: AsyncCallbackManagerForChainRun,
    ) -> list[Document]:
        """Get docs to run questioning over."""
        return inputs.pop(self.input_docs_key)

    @property
    def _chain_type(self) -> str:
        return "qa_with_sources_chain"

```

---

## High-Level Overview

**Module Description:**
Question answering with sources over documents.

**Summary:**
- **Imports**: 25 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 11 function definitions

---

## Detailed Walkthrough

### Classes

#### `BaseQAWithSourcesChain` (line 46)

Question answering chain with sources over documents.

**Methods**: `from_llm`, `from_chain_type`, `input_keys`, `output_keys`, `validate_naming`, `_split_sources`, `_get_docs`, `_call`

#### `QAWithSourcesChain` (line 227)

Question answering with sources over documents.

**Methods**: `input_keys`, `_get_docs`, `_chain_type`

### Functions

#### `from_llm(cls, llm, document_prompt, question_prompt, combine_prompt)` (line 59)

Construct the chain from an LLM.

#### `from_chain_type(cls, llm, chain_type, chain_type_kwargs)` (line 89)

Load chain from chain type.

#### `input_keys(self)` (line 111)

Expect input key.

#### `output_keys(self)` (line 116)

Return output key.

#### `validate_naming(cls, values)` (line 125)

Fix backwards compatibility in naming.

#### `_split_sources(self, answer)` (line 131)

Split sources from answer.

#### `_get_docs(self, inputs)` (line 145)

Get docs to run questioning over.

#### `_call(self, inputs, run_manager)` (line 153)

#### `input_keys(self)` (line 233)

Expect input key.

#### `_get_docs(self, inputs)` (line 238)

Get docs to run questioning over.

#### `_chain_type(self)` (line 258)

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `abc.ABC`
- `abc.abstractmethod`
- `inspect`
- `langchain_classic.chains.ReduceDocumentsChain`
- `langchain_classic.chains.base.Chain`
- `langchain_classic.chains.combine_documents.base.BaseCombineDocumentsChain`
- `langchain_classic.chains.combine_documents.map_reduce.MapReduceDocumentsChain`
- `langchain_classic.chains.combine_documents.stuff.StuffDocumentsChain`
- `langchain_classic.chains.llm.LLMChain`
- `langchain_classic.chains.qa_with_sources.loading.load_qa_with_sources_chain`
- `langchain_classic.chains.qa_with_sources.map_reduce_prompt.COMBINE_PROMPT`
- `langchain_classic.chains.qa_with_sources.map_reduce_prompt.EXAMPLE_PROMPT`
- `langchain_classic.chains.qa_with_sources.map_reduce_prompt.QUESTION_PROMPT`
- `langchain_core._api.deprecated`
- `langchain_core.callbacks.AsyncCallbackManagerForChainRun`
- `langchain_core.callbacks.CallbackManagerForChainRun`
- `langchain_core.documents.Document`
- `langchain_core.language_models.BaseLanguageModel`
- `langchain_core.prompts.BasePromptTemplate`
- `pydantic.ConfigDict`
- `pydantic.model_validator`
- `re`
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

Look for tests in: `libs/langchain/langchain_classic/chains/qa_with_sources/base_test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
