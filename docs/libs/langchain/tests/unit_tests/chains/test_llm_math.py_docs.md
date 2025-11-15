# File Documentation: libs/langchain/tests/unit_tests/chains/test_llm_math.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_llm_math.py`
- **Filename**: `test_llm_math.py`
- **Extension**: `.py`
- **Size**: 1,572 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/chains/test_llm_math.py`.

## Original Source

```py
"""Test LLM Math functionality."""

import pytest

from langchain_classic.chains.llm_math.base import LLMMathChain
from langchain_classic.chains.llm_math.prompt import _PROMPT_TEMPLATE
from tests.unit_tests.llms.fake_llm import FakeLLM


@pytest.fixture
def fake_llm_math_chain() -> LLMMathChain:
    """Fake LLM Math chain for testing."""
    complex_question = _PROMPT_TEMPLATE.format(question="What is the square root of 2?")
    queries = {
        _PROMPT_TEMPLATE.format(question="What is 1 plus 1?"): "Answer: 2",
        complex_question: "```text\n2**.5\n```",
        _PROMPT_TEMPLATE.format(question="foo"): "foo",
    }
    fake_llm = FakeLLM(queries=queries)
    return LLMMathChain.from_llm(fake_llm, input_key="q", output_key="a")


@pytest.mark.requires("numexpr")
def test_simple_question(fake_llm_math_chain: LLMMathChain) -> None:
    """Test simple question that should not need python."""
    question = "What is 1 plus 1?"
    output = fake_llm_math_chain.run(question)
    assert output == "Answer: 2"


@pytest.mark.requires("numexpr")
def test_complex_question(fake_llm_math_chain: LLMMathChain) -> None:
    """Test complex question that should need python."""
    question = "What is the square root of 2?"
    output = fake_llm_math_chain.run(question)
    assert output == f"Answer: {2**0.5}"


@pytest.mark.requires("numexpr")
def test_error(fake_llm_math_chain: LLMMathChain) -> None:
    """Test question that raises error."""
    with pytest.raises(ValueError, match="unknown format from LLM: foo"):
        fake_llm_math_chain.run("foo")

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/chains/test_llm_math.py`

This file contains 44 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_classic.chains.llm_math.base import LLMMathChain`
- `langchain_classic.chains.llm_math.prompt import _PROMPT_TEMPLATE`
- `tests.unit_tests.llms.fake_llm import FakeLLM`

#### Functions

This file defines the following functions:

- `fake_llm_math_chain()`
- `test_simple_question(fake_llm_math_chain: LLMMathChain)`
- `test_complex_question(fake_llm_math_chain: LLMMathChain)`
- `test_error(fake_llm_math_chain: LLMMathChain)`

#### Documentation

This file contains 5 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/chains/test_llm_math.py](../../../../../libs/langchain/tests/unit_tests/chains/test_llm_math.py)
- **Keyword Index**: [test_llm_math.py_kw.md](./test_llm_math.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

