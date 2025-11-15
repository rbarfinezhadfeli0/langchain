# File Documentation: libs/langchain/langchain_classic/evaluation/qa/generate_chain.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/evaluation/qa/generate_chain.py`
- **Filename**: `generate_chain.py`
- **Extension**: `.py`
- **Size**: 1,117 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/evaluation/qa/generate_chain.py`.

## Original Source

```py
"""LLM Chain for generating examples for question answering."""

from __future__ import annotations

from typing import Any

from langchain_core.language_models import BaseLanguageModel
from langchain_core.output_parsers import BaseLLMOutputParser
from pydantic import Field
from typing_extensions import override

from langchain_classic.chains.llm import LLMChain
from langchain_classic.evaluation.qa.generate_prompt import PROMPT
from langchain_classic.output_parsers.regex import RegexParser

_QA_OUTPUT_PARSER = RegexParser(
    regex=r"QUESTION: (.*?)\n+ANSWER: (.*)",
    output_keys=["query", "answer"],
)


class QAGenerateChain(LLMChain):
    """LLM Chain for generating examples for question answering."""

    output_parser: BaseLLMOutputParser = Field(default=_QA_OUTPUT_PARSER)
    output_key: str = "qa_pairs"

    @classmethod
    @override
    def is_lc_serializable(cls) -> bool:
        return False

    @classmethod
    def from_llm(cls, llm: BaseLanguageModel, **kwargs: Any) -> QAGenerateChain:
        """Load QA Generate Chain from LLM."""
        return cls(llm=llm, prompt=PROMPT, **kwargs)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/evaluation/qa/generate_chain.py`

This file contains 37 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `typing import Any`
- `langchain_core.language_models import BaseLanguageModel`
- `langchain_core.output_parsers import BaseLLMOutputParser`
- `pydantic import Field`
- `typing_extensions import override`
- `langchain_classic.chains.llm import LLMChain`
- `langchain_classic.evaluation.qa.generate_prompt import PROMPT`
- `langchain_classic.output_parsers.regex import RegexParser`

#### Classes

This file defines the following classes:

- `QAGenerateChain`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/evaluation/qa/generate_chain.py](../../../../../libs/langchain/langchain_classic/evaluation/qa/generate_chain.py)
- **Keyword Index**: [generate_chain.py_kw.md](./generate_chain.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

