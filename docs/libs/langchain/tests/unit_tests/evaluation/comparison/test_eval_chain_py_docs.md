# Documentation: libs/langchain/tests/unit_tests/evaluation/comparison/test_eval_chain.py

## File Metadata
- **Path**: `libs/langchain/tests/unit_tests/evaluation/comparison/test_eval_chain.py`
- **Type**: .py
- **Size**: 3807 bytes (3.72 KB)
- **Lines**: 123
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Test the comparison chains."""

import re

import pytest

from langchain_classic.evaluation.comparison.eval_chain import (
    LabeledPairwiseStringEvalChain,
    PairwiseStringEvalChain,
    PairwiseStringResultOutputParser,
    resolve_pairwise_criteria,
)
from langchain_classic.evaluation.criteria.eval_chain import Criteria
from tests.unit_tests.llms.fake_llm import FakeLLM


@pytest.mark.parametrize("criterion", list(Criteria))
def test_resolve_criteria_enum(criterion: Criteria) -> None:
    val = resolve_pairwise_criteria(criterion)
    assert isinstance(val, dict)
    assert next(iter(val)) == criterion.value


def test_resolve_criteria_list_enum() -> None:
    val = resolve_pairwise_criteria(list(Criteria))
    assert isinstance(val, dict)
    assert set(val.keys()) == {c.value for c in list(Criteria)}


def test_pairwise_string_result_output_parser_parse() -> None:
    output_parser = PairwiseStringResultOutputParser()
    text = """I like pie better than cake.
[[A]]"""
    got = output_parser.parse(text)
    want = {
        "reasoning": text,
        "value": "A",
        "score": 1,
    }
    assert got.get("reasoning") == want["reasoning"]
    assert got.get("value") == want["value"]
    assert got.get("score") == want["score"]

    text = """I like cake better than pie.
[[B]]"""
    got = output_parser.parse(text)
    want = {
        "reasoning": text,
        "value": "B",
        "score": 0,
    }
    assert got.get("reasoning") == want["reasoning"]
    assert got.get("value") == want["value"]
    assert got.get("score") == want["score"]

    text = """I like cake and pie.
[[C]]"""
    got = output_parser.parse(text)
    want = {
        "reasoning": text,
        "value": None,
        "score": 0.5,
    }
    assert got.get("reasoning") == want["reasoning"]
    assert got.get("value") == want["value"]
    assert got.get("score") == want["score"]


def test_pairwise_string_comparison_chain() -> None:
    llm = FakeLLM(
        queries={
            "a": "The values are the same.\n[[C]]",
            "b": "A is clearly better than b.\n[[A]]",
            "c": "B is clearly better than a.\n[[B]]",
        },
        sequential_responses=True,
    )
    chain = PairwiseStringEvalChain.from_llm(llm=llm)
    res = chain.evaluate_string_pairs(
        prediction="I like pie.",
        prediction_b="I love pie.",
        input="What is your favorite food?",
    )
    assert res["value"] is None
    assert res["score"] == 0.5
    assert res["reasoning"] == "The values are the same.\n[[C]]"
    res = chain.evaluate_string_pairs(
        prediction="I like pie.",
        prediction_b="I like pie.",
        input="What is your favorite food?",
    )
    assert res["value"] == "A"
    assert res["score"] == 1
    with pytest.warns(UserWarning, match=re.escape(chain._skip_reference_warning)):
        res = chain.evaluate_string_pairs(
            prediction="I like pie.",
            prediction_b="I hate pie.",
            input="What is your favorite food?",
            reference="I enjoy pie.",
        )
    assert res["value"] == "B"
    assert res["score"] == 0


def test_labeled_pairwise_string_comparison_chain_missing_ref() -> None:
    llm = FakeLLM(
        queries={
            "a": "The values are the same.\n[[C]]",
            "b": "A is clearly better than b.\n[[A]]",
            "c": "B is clearly better than a.\n[[B]]",
        },
        sequential_responses=True,
    )
    chain = LabeledPairwiseStringEvalChain.from_llm(llm=llm)
    with pytest.raises(
        ValueError, match="LabeledPairwiseStringEvalChain requires a reference string"
    ):
        chain.evaluate_string_pairs(
            prediction="I like pie.",
            prediction_b="I love pie.",
            input="What is your favorite food?",
        )

```

---

## High-Level Overview

**Module Description:**
Test the comparison chains.

**Summary:**
- **Imports**: 8 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 5 function definitions

---

## Detailed Walkthrough

### Functions

#### `test_resolve_criteria_enum(criterion)` (line 18)

#### `test_resolve_criteria_list_enum()` (line 24)

#### `test_pairwise_string_result_output_parser_parse()` (line 30)

#### `test_pairwise_string_comparison_chain()` (line 69)

#### `test_labeled_pairwise_string_comparison_chain_missing_ref()` (line 105)

### Dependencies

**Imported modules:**
- `langchain_classic.evaluation.comparison.eval_chain.LabeledPairwiseStringEvalChain`
- `langchain_classic.evaluation.comparison.eval_chain.PairwiseStringEvalChain`
- `langchain_classic.evaluation.comparison.eval_chain.PairwiseStringResultOutputParser`
- `langchain_classic.evaluation.comparison.eval_chain.resolve_pairwise_criteria`
- `langchain_classic.evaluation.criteria.eval_chain.Criteria`
- `pytest`
- `re`
- `tests.unit_tests.llms.fake_llm.FakeLLM`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain/tests/unit_tests/evaluation/comparison/test_eval_chain.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
