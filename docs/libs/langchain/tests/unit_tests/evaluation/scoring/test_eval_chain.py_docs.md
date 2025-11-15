# File Documentation: libs/langchain/tests/unit_tests/evaluation/scoring/test_eval_chain.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/evaluation/scoring/test_eval_chain.py`
- **Filename**: `test_eval_chain.py`
- **Extension**: `.py`
- **Size**: 2,490 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/evaluation/scoring/test_eval_chain.py`.

## Original Source

```py
"""Test the scoring chains."""

import re

import pytest

from langchain_classic.evaluation.scoring.eval_chain import (
    LabeledScoreStringEvalChain,
    ScoreStringEvalChain,
    ScoreStringResultOutputParser,
)
from tests.unit_tests.llms.fake_llm import FakeLLM


def test_pairwise_string_result_output_parser_parse() -> None:
    output_parser = ScoreStringResultOutputParser()
    text = """This answer is really good.
Rating: [[10]]"""
    got = output_parser.parse(text)
    want = {
        "reasoning": text,
        "score": 10,
    }
    assert got.get("reasoning") == want["reasoning"]
    assert got.get("score") == want["score"]

    text = """This answer is really good.
Rating: 10"""
    with pytest.raises(
        ValueError, match="Output must contain a double bracketed string"
    ):
        output_parser.parse(text)

    text = """This answer is really good.
Rating: [[0]]"""
    # Rating is not in range [1, 10]
    with pytest.raises(ValueError, match="with the verdict between 1 and 10"):
        output_parser.parse(text)


def test_pairwise_string_comparison_chain() -> None:
    llm = FakeLLM(
        queries={
            "a": "This is a rather good answer. Rating: [[9]]",
            "b": "This is a rather bad answer. Rating: [[1]]",
        },
        sequential_responses=True,
    )
    chain = ScoreStringEvalChain.from_llm(llm=llm)
    res = chain.evaluate_strings(
        prediction="I like pie.",
        input="What is your favorite food?",
    )
    assert res["score"] == 9
    assert res["reasoning"] == "This is a rather good answer. Rating: [[9]]"
    with pytest.warns(UserWarning, match=re.escape(chain._skip_reference_warning)):
        res = chain.evaluate_strings(
            prediction="I like pie.",
            input="What is your favorite food?",
            reference="I enjoy pie.",
        )
    assert res["score"] == 1
    assert res["reasoning"] == "This is a rather bad answer. Rating: [[1]]"


def test_labeled_pairwise_string_comparison_chain_missing_ref() -> None:
    llm = FakeLLM(
        queries={
            "a": "This is a rather good answer. Rating: [[9]]",
        },
        sequential_responses=True,
    )
    chain = LabeledScoreStringEvalChain.from_llm(llm=llm)
    with pytest.raises(
        ValueError, match="LabeledScoreStringEvalChain requires a reference string"
    ):
        chain.evaluate_strings(
            prediction="I like pie.",
            input="What is your favorite food?",
        )

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/evaluation/scoring/test_eval_chain.py`

This file contains 81 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `re`
- `pytest`
- `langchain_classic.evaluation.scoring.eval_chain import (`
- `tests.unit_tests.llms.fake_llm import FakeLLM`

#### Functions

This file defines the following functions:

- `test_pairwise_string_result_output_parser_parse()`
- `test_pairwise_string_comparison_chain()`
- `test_labeled_pairwise_string_comparison_chain_missing_ref()`

#### Documentation

This file contains 4 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/evaluation/scoring/test_eval_chain.py](../../../../../../libs/langchain/tests/unit_tests/evaluation/scoring/test_eval_chain.py)
- **Keyword Index**: [test_eval_chain.py_kw.md](./test_eval_chain.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

