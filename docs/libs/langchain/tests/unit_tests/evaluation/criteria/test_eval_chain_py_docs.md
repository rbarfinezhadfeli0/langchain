# Documentation: libs/langchain/tests/unit_tests/evaluation/criteria/test_eval_chain.py

## File Metadata
- **Path**: `libs/langchain/tests/unit_tests/evaluation/criteria/test_eval_chain.py`
- **Type**: .py
- **Size**: 3547 bytes (3.46 KB)
- **Lines**: 102
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Test the criteria eval chain."""

import pytest

from langchain_classic.evaluation.criteria.eval_chain import (
    _SUPPORTED_CRITERIA,
    Criteria,
    CriteriaEvalChain,
    CriteriaResultOutputParser,
    LabeledCriteriaEvalChain,
)
from langchain_classic.evaluation.schema import StringEvaluator
from tests.unit_tests.llms.fake_llm import FakeLLM


def test_resolve_criteria_str() -> None:
    assert CriteriaEvalChain.resolve_criteria("helpfulness") == {
        "helpfulness": _SUPPORTED_CRITERIA[Criteria.HELPFULNESS],
    }
    assert CriteriaEvalChain.resolve_criteria("correctness") == {
        "correctness": _SUPPORTED_CRITERIA[Criteria.CORRECTNESS],
    }


@pytest.mark.parametrize(
    ("text", "want"),
    [
        ("Y", {"reasoning": "", "value": "Y", "score": 1}),
        (
            "Here is my step-by-step reasoning for the given criteria:\n"
            'The criterion is: "Do you like cake?" I like cake.\n'
            "Y",
            {
                "reasoning": "Here is my step-by-step reasoning for the given criteria:"
                '\nThe criterion is: "Do you like cake?" I like cake.',
                "value": "Y",
                "score": 1,
            },
        ),
        (
            " NThe submission N is correct, accurate, and factual. It accurately"
            " identifies the specific effects of knowledge and interest on"
            " these factors. Therefore, the submission Y meets the criteria. Y",
            {
                "reasoning": "NThe submission N is correct, accurate, and factual. It"
                " accurately identifies the specific effects of knowledge and interest"
                " on these factors. Therefore, the submission Y meets the criteria.",
                "value": "Y",
                "score": 1,
            },
        ),
    ],
)
def test_criteria_result_output_parser_parse(text: str, want: dict) -> None:
    output_parser = CriteriaResultOutputParser()
    got = output_parser.parse(text)
    assert got.get("reasoning") == want["reasoning"]
    assert got.get("value") == want["value"]
    assert got.get("score") == want["score"]


@pytest.mark.parametrize("criterion", list(Criteria))
def test_resolve_criteria_enum(criterion: Criteria) -> None:
    assert CriteriaEvalChain.resolve_criteria(criterion) == {
        criterion.value: _SUPPORTED_CRITERIA[criterion],
    }


def test_criteria_eval_chain() -> None:
    chain = CriteriaEvalChain.from_llm(
        llm=FakeLLM(
            queries={"text": "The meaning of life\nY"},
            sequential_responses=True,
        ),
        criteria={"my criterion": "my criterion description"},
    )
    with pytest.warns(UserWarning, match=chain._skip_reference_warning):
        result = chain.evaluate_strings(
            prediction="my prediction",
            reference="my reference",
            input="my input",
        )
    assert result["reasoning"] == "The meaning of life"


def test_criteria_eval_chain_missing_reference() -> None:
    chain = LabeledCriteriaEvalChain.from_llm(
        llm=FakeLLM(
            queries={"text": "The meaning of life\nY"},
            sequential_responses=True,
        ),
        criteria={"my criterion": "my criterion description"},
    )
    with pytest.raises(
        ValueError, match="LabeledCriteriaEvalChain requires a reference string"
    ):
        chain.evaluate_strings(prediction="my prediction", input="my input")


def test_implements_string_protocol() -> None:
    assert issubclass(CriteriaEvalChain, StringEvaluator)

```

---

## High-Level Overview

**Module Description:**
Test the criteria eval chain.

**Summary:**
- **Imports**: 8 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 6 function definitions

---

## Detailed Walkthrough

### Functions

#### `test_resolve_criteria_str()` (line 16)

#### `test_criteria_result_output_parser_parse(text, want)` (line 54)

#### `test_resolve_criteria_enum(criterion)` (line 63)

#### `test_criteria_eval_chain()` (line 69)

#### `test_criteria_eval_chain_missing_reference()` (line 86)

#### `test_implements_string_protocol()` (line 100)

### Dependencies

**Imported modules:**
- `langchain_classic.evaluation.criteria.eval_chain.Criteria`
- `langchain_classic.evaluation.criteria.eval_chain.CriteriaEvalChain`
- `langchain_classic.evaluation.criteria.eval_chain.CriteriaResultOutputParser`
- `langchain_classic.evaluation.criteria.eval_chain.LabeledCriteriaEvalChain`
- `langchain_classic.evaluation.criteria.eval_chain._SUPPORTED_CRITERIA`
- `langchain_classic.evaluation.schema.StringEvaluator`
- `pytest`
- `tests.unit_tests.llms.fake_llm.FakeLLM`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain/tests/unit_tests/evaluation/criteria/test_eval_chain.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
