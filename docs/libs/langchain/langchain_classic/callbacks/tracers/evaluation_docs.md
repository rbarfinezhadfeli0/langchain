# Documentation: evaluation.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/callbacks/tracers/evaluation.py`
- **Type**: .py
- **Size**: 234 bytes
- **Lines**: 9

## Original Source

```py
"""A tracer that runs evaluators over completed runs."""

from langchain_core.tracers.evaluation import (
    EvaluatorCallbackHandler,
    wait_for_all_evaluators,
)

__all__ = ["EvaluatorCallbackHandler", "wait_for_all_evaluators"]

```

## Overview

This is a Python source file: `evaluation.py`

- Imports external modules

### Module Documentation

A tracer that runs evaluators over completed runs.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_evaluation.py` or `libs_langchain_langchain_classic_callbacks_tracers_evaluation_test.py`
