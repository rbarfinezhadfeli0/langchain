# File Documentation: libs/core/tests/unit_tests/example_selectors/test_base.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/example_selectors/test_base.py`
- **Filename**: `test_base.py`
- **Extension**: `.py`
- **Size**: 816 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/example_selectors/test_base.py`.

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

## High-Level Overview

**File**: `libs/core/tests/unit_tests/example_selectors/test_base.py`

This file contains 28 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing_extensions import override`
- `langchain_core.example_selectors import BaseExampleSelector`

#### Classes

This file defines the following classes:

- `DummyExampleSelector`

## Related Files

- **Source**: [libs/core/tests/unit_tests/example_selectors/test_base.py](../../../../../libs/core/tests/unit_tests/example_selectors/test_base.py)
- **Keyword Index**: [test_base.py_kw.md](./test_base.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

