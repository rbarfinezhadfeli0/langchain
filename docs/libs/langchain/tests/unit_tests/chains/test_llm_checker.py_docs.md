# File Documentation: libs/langchain/tests/unit_tests/chains/test_llm_checker.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_llm_checker.py`
- **Filename**: `test_llm_checker.py`
- **Extension**: `.py`
- **Size**: 1,989 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/chains/test_llm_checker.py`.

## Original Source

```py
"""Test LLMCheckerChain functionality."""

import pytest

from langchain_classic.chains.llm_checker.base import LLMCheckerChain
from langchain_classic.chains.llm_checker.prompt import (
    _CHECK_ASSERTIONS_TEMPLATE,
    _CREATE_DRAFT_ANSWER_TEMPLATE,
    _LIST_ASSERTIONS_TEMPLATE,
    _REVISED_ANSWER_TEMPLATE,
)
from tests.unit_tests.llms.fake_llm import FakeLLM


@pytest.fixture
def fake_llm_checker_chain() -> LLMCheckerChain:
    """Fake LLMCheckerChain for testing."""
    queries = {
        _CREATE_DRAFT_ANSWER_TEMPLATE.format(
            question="Which mammal lays the biggest eggs?",
        ): "I don't know which mammal layers the biggest eggs.",
        _LIST_ASSERTIONS_TEMPLATE.format(
            statement="I don't know which mammal layers the biggest eggs.",
        ): "1) I know that mammals lay eggs.\n"
        "2) I know that birds lay eggs.\n"
        "3) I know that birds are mammals.",
        _CHECK_ASSERTIONS_TEMPLATE.format(
            assertions="1) I know that mammals lay eggs.\n"
            "2) I know that birds lay eggs.\n"
            "3) I know that birds are mammals.",
        ): "1) I know that mammals lay eggs. TRUE\n"
        "2) I know that birds lay eggs. TRUE\n"
        "3) I know that birds are mammals. TRUE",
        _REVISED_ANSWER_TEMPLATE.format(
            checked_assertions="1) I know that mammals lay eggs. TRUE\n"
            "2) I know that birds lay eggs. TRUE\n"
            "3) I know that birds are mammals. TRUE",
            question="Which mammal lays the biggest eggs?",
        ): "I still don't know.",
    }
    fake_llm = FakeLLM(queries=queries)
    return LLMCheckerChain.from_llm(fake_llm, input_key="q", output_key="a")


def test_simple_question(fake_llm_checker_chain: LLMCheckerChain) -> None:
    """Test simple question that should not need python."""
    question = "Which mammal lays the biggest eggs?"
    output = fake_llm_checker_chain.run(question)
    assert output == "I still don't know."

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/chains/test_llm_checker.py`

This file contains 50 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_classic.chains.llm_checker.base import LLMCheckerChain`
- `langchain_classic.chains.llm_checker.prompt import (`
- `tests.unit_tests.llms.fake_llm import FakeLLM`

#### Functions

This file defines the following functions:

- `fake_llm_checker_chain()`
- `test_simple_question(fake_llm_checker_chain: LLMCheckerChain)`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/chains/test_llm_checker.py](../../../../../libs/langchain/tests/unit_tests/chains/test_llm_checker.py)
- **Keyword Index**: [test_llm_checker.py_kw.md](./test_llm_checker.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

