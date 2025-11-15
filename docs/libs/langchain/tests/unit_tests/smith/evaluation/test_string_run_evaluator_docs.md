# Documentation: test_string_run_evaluator.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/smith/evaluation/test_string_run_evaluator.py`
- **Type**: .py
- **Size**: 849 bytes
- **Lines**: 27

## Original Source

```py
"""Tests for the string run evaluator."""

from unittest.mock import MagicMock

from langchain_classic.evaluation import criteria
from langchain_classic.smith.evaluation.string_run_evaluator import (
    ChainStringRunMapper,
    StringRunEvaluatorChain,
)
from tests.unit_tests.llms import fake_llm


def test_evaluate_run() -> None:
    run_mapper = ChainStringRunMapper()
    string_evaluator = criteria.CriteriaEvalChain.from_llm(fake_llm.FakeLLM())
    evaluator = StringRunEvaluatorChain(
        run_mapper=run_mapper,
        example_mapper=None,
        name="test_evaluator",
        string_evaluator=string_evaluator,
    )
    run = MagicMock()
    example = MagicMock()
    res = evaluator.evaluate_run(run, example)
    assert str(res.comment).startswith("Error evaluating run ")
    assert res.key == string_evaluator.evaluation_name

```

## Overview

This is a Python source file: `test_string_run_evaluator.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Tests for the string run evaluator.

## Detailed Analysis

### Functions

#### `test_evaluate_run()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
