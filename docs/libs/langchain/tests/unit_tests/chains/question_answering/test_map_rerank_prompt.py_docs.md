# File Documentation: libs/langchain/tests/unit_tests/chains/question_answering/test_map_rerank_prompt.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/question_answering/test_map_rerank_prompt.py`
- **Filename**: `test_map_rerank_prompt.py`
- **Extension**: `.py`
- **Size**: 610 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/chains/question_answering/test_map_rerank_prompt.py`.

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

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/chains/question_answering/test_map_rerank_prompt.py`

This file contains 23 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_classic.chains.question_answering.map_rerank_prompt import output_parser`

#### Functions

This file defines the following functions:

- `test_parse_scores(answer: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/chains/question_answering/test_map_rerank_prompt.py](../../../../../../libs/langchain/tests/unit_tests/chains/question_answering/test_map_rerank_prompt.py)
- **Keyword Index**: [test_map_rerank_prompt.py_kw.md](./test_map_rerank_prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

