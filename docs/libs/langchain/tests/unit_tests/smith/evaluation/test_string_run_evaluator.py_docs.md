# File Documentation: libs/langchain/tests/unit_tests/smith/evaluation/test_string_run_evaluator.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/smith/evaluation/test_string_run_evaluator.py`
- **Filename**: `test_string_run_evaluator.py`
- **Extension**: `.py`
- **Size**: 849 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/smith/evaluation/test_string_run_evaluator.py`.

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

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/smith/evaluation/test_string_run_evaluator.py`

This file contains 27 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `unittest.mock import MagicMock`
- `langchain_classic.evaluation import criteria`
- `langchain_classic.smith.evaluation.string_run_evaluator import (`
- `tests.unit_tests.llms import fake_llm`

#### Functions

This file defines the following functions:

- `test_evaluate_run()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/smith/evaluation/test_string_run_evaluator.py](../../../../../../libs/langchain/tests/unit_tests/smith/evaluation/test_string_run_evaluator.py)
- **Keyword Index**: [test_string_run_evaluator.py_kw.md](./test_string_run_evaluator.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

