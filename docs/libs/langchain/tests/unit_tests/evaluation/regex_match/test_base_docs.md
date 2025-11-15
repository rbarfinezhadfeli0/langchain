# Documentation: test_base.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/evaluation/regex_match/test_base.py`
- **Type**: .py
- **Size**: 1400 bytes
- **Lines**: 49

## Original Source

```py
import re

import pytest

from langchain_classic.evaluation import RegexMatchStringEvaluator


@pytest.fixture
def regex_match_string_evaluator() -> RegexMatchStringEvaluator:
    """Create a RegexMatchStringEvaluator with default configuration."""
    return RegexMatchStringEvaluator()


@pytest.fixture
def regex_match_string_evaluator_ignore_case() -> RegexMatchStringEvaluator:
    """Create a RegexMatchStringEvaluator with IGNORECASE flag."""
    return RegexMatchStringEvaluator(flags=re.IGNORECASE)


def test_default_regex_matching(
    regex_match_string_evaluator: RegexMatchStringEvaluator,
) -> None:
    prediction = "Mindy is the CTO"
    reference = "^Mindy.*CTO$"
    result = regex_match_string_evaluator.evaluate_strings(
        prediction=prediction,
        reference=reference,
    )
    assert result["score"] == 1.0

    reference = "^Mike.*CEO$"
    result = regex_match_string_evaluator.evaluate_strings(
        prediction=prediction,
        reference=reference,
    )
    assert result["score"] == 0.0


def test_regex_matching_with_ignore_case(
    regex_match_string_evaluator_ignore_case: RegexMatchStringEvaluator,
) -> None:
    prediction = "Mindy is the CTO"
    reference = "^mindy.*cto$"
    result = regex_match_string_evaluator_ignore_case.evaluate_strings(
        prediction=prediction,
        reference=reference,
    )
    assert result["score"] == 1.0

```

## Overview

This is a Python source file: `test_base.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Create a RegexMatchStringEvaluator with default configuration.

## Detailed Analysis

### Functions

#### `regex_match_string_evaluator()`
- Returns: `RegexMatchStringEvaluator`

#### `regex_match_string_evaluator_ignore_case()`
- Returns: `RegexMatchStringEvaluator`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
