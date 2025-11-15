# Documentation: test_base.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/example_selectors/test_base.py`
- **Type**: .py
- **Size**: 816 bytes
- **Lines**: 28

## Original Source

```py
from typing_extensions import override

from langchain_core.example_selectors import BaseExampleSelector


class DummyExampleSelector(BaseExampleSelector):
    def __init__(self) -> None:
        self.example: dict[str, str] | None = None

    def add_example(self, example: dict[str, str]) -> None:
        self.example = example

    @override
    def select_examples(self, input_variables: dict[str, str]) -> list[dict]:
        return [input_variables]


async def test_aadd_example() -> None:
    selector = DummyExampleSelector()
    await selector.aadd_example({"foo": "bar"})
    assert selector.example == {"foo": "bar"}


async def test_aselect_examples() -> None:
    selector = DummyExampleSelector()
    examples = await selector.aselect_examples({"foo": "bar"})
    assert examples == [{"foo": "bar"}]

```

## Overview

This is a Python source file: `test_base.py`

- Contains class definitions
- Contains function definitions
- Imports external modules
- Uses asynchronous programming

## Detailed Analysis

### Classes

#### `DummyExampleSelector`
- Inherits from: `BaseExampleSelector`

### Functions

#### `test_aadd_example()`
- Returns: `None`

#### `test_aselect_examples()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
