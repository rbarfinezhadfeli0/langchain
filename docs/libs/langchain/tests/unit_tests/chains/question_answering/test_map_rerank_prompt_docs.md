# Documentation: test_map_rerank_prompt.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/question_answering/test_map_rerank_prompt.py`
- **Type**: .py
- **Size**: 610 bytes
- **Lines**: 23

## Original Source

```py
"""Test map_rerank parser."""

import pytest

from langchain_classic.chains.question_answering.map_rerank_prompt import output_parser

GOOD_SCORE = "foo bar answer.\nScore: 80"
SCORE_WITH_EXPLANATION = (
    "foo bar answer.\n"
    "Score: 80 (fully answers the question, "
    "but could provide more detail on the specific error message)"
)


@pytest.mark.parametrize("answer", [GOOD_SCORE, SCORE_WITH_EXPLANATION])
def test_parse_scores(answer: str) -> None:
    result = output_parser.parse(answer)

    assert result["answer"] == "foo bar answer."

    score = int(result["score"])
    assert score == 80

```

## Overview

This is a Python source file: `test_map_rerank_prompt.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test map_rerank parser.

## Detailed Analysis

### Functions

#### `test_parse_scores(answer: str)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
