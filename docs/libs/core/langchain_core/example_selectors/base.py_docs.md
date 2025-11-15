# File Documentation: libs/core/langchain_core/example_selectors/base.py

## File Metadata

- **Path**: `libs/core/langchain_core/example_selectors/base.py`
- **Filename**: `base.py`
- **Extension**: `.py`
- **Size**: 1,716 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/example_selectors/base.py`.

## Original Source

```py
"""Interface for selecting examples to include in prompts."""

from abc import ABC, abstractmethod
from typing import Any

from langchain_core.runnables import run_in_executor


class BaseExampleSelector(ABC):
    """Interface for selecting examples to include in prompts."""

    @abstractmethod
    def add_example(self, example: dict[str, str]) -> Any:
        """Add new example to store.

        Args:
            example: A dictionary with keys as input variables
                and values as their values.

        Returns:
            Any return value.
        """

    async def aadd_example(self, example: dict[str, str]) -> Any:
        """Async add new example to store.

        Args:
            example: A dictionary with keys as input variables
                and values as their values.

        Returns:
            Any return value.
        """
        return await run_in_executor(None, self.add_example, example)

    @abstractmethod
    def select_examples(self, input_variables: dict[str, str]) -> list[dict]:
        """Select which examples to use based on the inputs.

        Args:
            input_variables: A dictionary with keys as input variables
                and values as their values.

        Returns:
            A list of examples.
        """

    async def aselect_examples(self, input_variables: dict[str, str]) -> list[dict]:
        """Async select which examples to use based on the inputs.

        Args:
            input_variables: A dictionary with keys as input variables
                and values as their values.

        Returns:
            A list of examples.
        """
        return await run_in_executor(None, self.select_examples, input_variables)

```

## High-Level Overview

**File**: `libs/core/langchain_core/example_selectors/base.py`

This file contains 59 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `abc import ABC, abstractmethod`
- `typing import Any`
- `langchain_core.runnables import run_in_executor`

#### Classes

This file defines the following classes:

- `BaseExampleSelector`

#### Documentation

This file contains 6 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/example_selectors/base.py](../../../../libs/core/langchain_core/example_selectors/base.py)
- **Keyword Index**: [base.py_kw.md](./base.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

