# File Documentation: libs/core/tests/unit_tests/example_selectors/test_length_based_example_selector.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/example_selectors/test_length_based_example_selector.py`
- **Filename**: `test_length_based_example_selector.py`
- **Extension**: `.py`
- **Size**: 2,166 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/example_selectors/test_length_based_example_selector.py`.

## Original Source

```py
"""Test functionality related to length based selector."""

import pytest

from langchain_core.example_selectors import (
    LengthBasedExampleSelector,
)
from langchain_core.prompts import PromptTemplate

EXAMPLES = [
    {"question": "Question: who are you?\nAnswer: foo"},
    {"question": "Question: who are you?\nAnswer: foo"},
]


@pytest.fixture
def selector() -> LengthBasedExampleSelector:
    """Get length based selector to use in tests."""
    prompts = PromptTemplate(input_variables=["question"], template="{question}")
    return LengthBasedExampleSelector(
        examples=EXAMPLES,
        example_prompt=prompts,
        max_length=30,
    )


def test_selector_valid(selector: LengthBasedExampleSelector) -> None:
    """Test LengthBasedExampleSelector can select examples.."""
    short_question = "Short question?"
    output = selector.select_examples({"question": short_question})
    assert output == EXAMPLES


def test_selector_add_example(selector: LengthBasedExampleSelector) -> None:
    """Test LengthBasedExampleSelector can add an example."""
    new_example = {"question": "Question: what are you?\nAnswer: bar"}
    selector.add_example(new_example)
    short_question = "Short question?"
    output = selector.select_examples({"question": short_question})
    assert output == [*EXAMPLES, new_example]


def test_selector_trims_one_example(selector: LengthBasedExampleSelector) -> None:
    """Test LengthBasedExampleSelector can trim one example."""
    long_question = """I am writing a really long question,
    this probably is going to affect the example right?"""
    output = selector.select_examples({"question": long_question})
    assert output == EXAMPLES[:1]


def test_selector_trims_all_examples(
    selector: LengthBasedExampleSelector,
) -> None:
    """Test LengthBasedExampleSelector can trim all examples."""
    longest_question = """This question is super super super,
    super super super super super super super super super super super,
    super super super super long, this will affect the example right?"""
    output = selector.select_examples({"question": longest_question})
    assert output == []

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/example_selectors/test_length_based_example_selector.py`

This file contains 60 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.example_selectors import (`
- `langchain_core.prompts import PromptTemplate`

#### Functions

This file defines the following functions:

- `selector()`
- `test_selector_valid(selector: LengthBasedExampleSelector)`
- `test_selector_add_example(selector: LengthBasedExampleSelector)`
- `test_selector_trims_one_example(selector: LengthBasedExampleSelector)`
- `test_selector_trims_all_examples(
    selector: LengthBasedExampleSelector,
)`

#### Documentation

This file contains 8 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/tests/unit_tests/example_selectors/test_length_based_example_selector.py](../../../../../libs/core/tests/unit_tests/example_selectors/test_length_based_example_selector.py)
- **Keyword Index**: [test_length_based_example_selector.py_kw.md](./test_length_based_example_selector.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

