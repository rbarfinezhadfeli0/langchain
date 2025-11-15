# Documentation: libs/langchain/tests/unit_tests/evaluation/string_distance/test_base.py

## File Metadata
- **Path**: `libs/langchain/tests/unit_tests/evaluation/string_distance/test_base.py`
- **Type**: .py
- **Size**: 4148 bytes (4.05 KB)
- **Lines**: 123
- **Last Modified**: 1763196664.0

---

## Original Source

```py
import pytest

from langchain_classic.evaluation.string_distance import (
    PairwiseStringDistanceEvalChain,
    StringDistance,
    StringDistanceEvalChain,
)


@pytest.mark.requires("rapidfuzz")
@pytest.mark.parametrize("distance", list(StringDistance))
def test_zero_distance(distance: StringDistance) -> None:
    eval_chain = StringDistanceEvalChain(distance=distance)
    string = "三人行则必有我师"
    result = eval_chain.evaluate_strings(prediction=string, reference=string)
    assert "score" in result
    assert result["score"] == 0


@pytest.mark.requires("rapidfuzz")
@pytest.mark.parametrize("distance", list(StringDistance))
async def test_zero_distance_async(distance: StringDistance) -> None:
    eval_chain = StringDistanceEvalChain(distance=distance)
    string = "三人行则必有我师"
    result = await eval_chain.aevaluate_strings(prediction=string, reference=string)
    assert "score" in result
    assert result["score"] == 0


@pytest.mark.requires("rapidfuzz")
@pytest.mark.parametrize("distance", list(StringDistance))
@pytest.mark.parametrize("normalize_score", [True, False])
def test_zero_distance_pairwise(
    *,
    distance: StringDistance,
    normalize_score: bool,
) -> None:
    eval_chain = PairwiseStringDistanceEvalChain(
        distance=distance,
        normalize_score=normalize_score,
    )
    string = "三人行则必有我师"
    result = eval_chain.evaluate_string_pairs(prediction=string, prediction_b=string)
    assert "score" in result
    assert result["score"] == 0


@pytest.mark.requires("rapidfuzz")
@pytest.mark.parametrize("distance", list(StringDistance))
async def test_zero_distance_pairwise_async(distance: StringDistance) -> None:
    eval_chain = PairwiseStringDistanceEvalChain(distance=distance)
    string = "三人行则必有我师"
    result = await eval_chain.aevaluate_string_pairs(
        prediction=string,
        prediction_b=string,
    )
    assert "score" in result
    assert result["score"] == 0


valid_distances = [
    distance for distance in StringDistance if distance != StringDistance.HAMMING
]


@pytest.mark.requires("rapidfuzz")
@pytest.mark.parametrize("distance", valid_distances)
@pytest.mark.parametrize("normalize_score", [True, False])
def test_non_zero_distance(*, distance: StringDistance, normalize_score: bool) -> None:
    eval_chain = StringDistanceEvalChain(
        distance=distance,
        normalize_score=normalize_score,
    )
    prediction = "I like to eat apples."
    reference = "I like apples."
    result = eval_chain.evaluate_strings(prediction=prediction, reference=reference)
    assert "score" in result
    assert result["score"] > 0
    if normalize_score:
        assert result["score"] < 1.0


@pytest.mark.requires("rapidfuzz")
@pytest.mark.parametrize("distance", valid_distances)
async def test_non_zero_distance_async(distance: StringDistance) -> None:
    eval_chain = StringDistanceEvalChain(distance=distance)
    prediction = "I like to eat apples."
    reference = "I like apples."
    result = await eval_chain.aevaluate_strings(
        prediction=prediction,
        reference=reference,
    )
    assert "score" in result
    assert 0 < result["score"] < 1.0


@pytest.mark.requires("rapidfuzz")
@pytest.mark.parametrize("distance", valid_distances)
def test_non_zero_distance_pairwise(distance: StringDistance) -> None:
    eval_chain = PairwiseStringDistanceEvalChain(distance=distance)
    prediction = "I like to eat apples."
    reference = "I like apples."
    result = eval_chain.evaluate_string_pairs(
        prediction=prediction,
        prediction_b=reference,
    )
    assert "score" in result
    assert 0 < result["score"] < 1.0


@pytest.mark.requires("rapidfuzz")
@pytest.mark.parametrize("distance", valid_distances)
async def test_non_zero_distance_pairwise_async(distance: StringDistance) -> None:
    eval_chain = PairwiseStringDistanceEvalChain(distance=distance)
    prediction = "I like to eat apples."
    reference = "I like apples."
    result = await eval_chain.aevaluate_string_pairs(
        prediction=prediction,
        prediction_b=reference,
    )
    assert "score" in result
    assert 0 < result["score"] < 1.0

```

---

## High-Level Overview

**Summary:**
- **Imports**: 4 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 4 function definitions

---

## Detailed Walkthrough

### Functions

#### `test_zero_distance(distance)` (line 12)

#### `test_zero_distance_pairwise()` (line 33)

#### `test_non_zero_distance()` (line 69)

#### `test_non_zero_distance_pairwise(distance)` (line 99)

### Dependencies

**Imported modules:**
- `langchain_classic.evaluation.string_distance.PairwiseStringDistanceEvalChain`
- `langchain_classic.evaluation.string_distance.StringDistance`
- `langchain_classic.evaluation.string_distance.StringDistanceEvalChain`
- `pytest`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain/tests/unit_tests/evaluation/string_distance/test_base.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
