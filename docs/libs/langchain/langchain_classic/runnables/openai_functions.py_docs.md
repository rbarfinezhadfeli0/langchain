# File Documentation: libs/langchain/langchain_classic/runnables/openai_functions.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/runnables/openai_functions.py`
- **Filename**: `openai_functions.py`
- **Extension**: `.py`
- **Size**: 1,965 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/runnables/openai_functions.py`.

## Original Source

```py
from collections.abc import Callable, Mapping
from operator import itemgetter
from typing import Any

from langchain_core.messages import BaseMessage
from langchain_core.output_parsers.openai_functions import JsonOutputFunctionsParser
from langchain_core.runnables import RouterRunnable, Runnable
from langchain_core.runnables.base import RunnableBindingBase
from typing_extensions import TypedDict


class OpenAIFunction(TypedDict):
    """A function description for `ChatOpenAI`."""

    name: str
    """The name of the function."""
    description: str
    """The description of the function."""
    parameters: dict
    """The parameters to the function."""


class OpenAIFunctionsRouter(RunnableBindingBase[BaseMessage, Any]):  # type: ignore[no-redef]
    """A runnable that routes to the selected function."""

    functions: list[OpenAIFunction] | None

    def __init__(
        self,
        runnables: Mapping[
            str,
            Runnable[dict, Any] | Callable[[dict], Any],
        ],
        functions: list[OpenAIFunction] | None = None,
    ):
        """Initialize the `OpenAIFunctionsRouter`.

        Args:
            runnables: A mapping of function names to runnables.
            functions: Optional list of functions to check against the runnables.
        """
        if functions is not None:
            if len(functions) != len(runnables):
                msg = "The number of functions does not match the number of runnables."
                raise ValueError(msg)
            if not all(func["name"] in runnables for func in functions):
                msg = "One or more function names are not found in runnables."
                raise ValueError(msg)
        router = (
            JsonOutputFunctionsParser(args_only=False)
            | {"key": itemgetter("name"), "input": itemgetter("arguments")}
            | RouterRunnable(runnables)
        )
        super().__init__(bound=router, kwargs={}, functions=functions)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/runnables/openai_functions.py`

This file contains 55 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Callable, Mapping`
- `operator import itemgetter`
- `typing import Any`
- `langchain_core.messages import BaseMessage`
- `langchain_core.output_parsers.openai_functions import JsonOutputFunctionsParser`
- `langchain_core.runnables import RouterRunnable, Runnable`
- `langchain_core.runnables.base import RunnableBindingBase`
- `typing_extensions import TypedDict`

#### Classes

This file defines the following classes:

- `OpenAIFunction`
- `OpenAIFunctionsRouter`

#### Documentation

This file contains 6 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/runnables/openai_functions.py](../../../../libs/langchain/langchain_classic/runnables/openai_functions.py)
- **Keyword Index**: [openai_functions.py_kw.md](./openai_functions.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

