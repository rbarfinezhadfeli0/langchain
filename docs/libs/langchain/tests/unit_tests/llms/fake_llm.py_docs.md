# File Documentation: libs/langchain/tests/unit_tests/llms/fake_llm.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/llms/fake_llm.py`
- **Filename**: `fake_llm.py`
- **Extension**: `.py`
- **Size**: 1,833 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/llms/fake_llm.py`.

## Original Source

```py
"""Fake LLM wrapper for testing purposes."""

from collections.abc import Mapping
from typing import Any, cast

from langchain_core.callbacks.manager import CallbackManagerForLLMRun
from langchain_core.language_models.llms import LLM
from pydantic import model_validator
from typing_extensions import override


class FakeLLM(LLM):
    """Fake LLM wrapper for testing purposes."""

    queries: Mapping | None = None
    sequential_responses: bool | None = False
    response_index: int = 0

    @model_validator(mode="before")
    @classmethod
    def check_queries_required(cls, values: dict) -> dict:
        if values.get("sequential_response") and not values.get("queries"):
            msg = "queries is required when sequential_response is set to True"
            raise ValueError(msg)
        return values

    def get_num_tokens(self, text: str) -> int:
        """Return number of tokens."""
        return len(text.split())

    @property
    def _llm_type(self) -> str:
        """Return type of llm."""
        return "fake"

    @override
    def _call(
        self,
        prompt: str,
        stop: list[str] | None = None,
        run_manager: CallbackManagerForLLMRun | None = None,
        **kwargs: Any,
    ) -> str:
        if self.sequential_responses:
            return self._get_next_response_in_sequence
        if self.queries is not None:
            return self.queries[prompt]
        if stop is None:
            return "foo"
        return "bar"

    @property
    def _identifying_params(self) -> dict[str, Any]:
        return {}

    @property
    def _get_next_response_in_sequence(self) -> str:
        queries = cast("Mapping", self.queries)
        response = queries[list(queries.keys())[self.response_index]]
        self.response_index = self.response_index + 1
        return response

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/llms/fake_llm.py`

This file contains 62 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Mapping`
- `typing import Any, cast`
- `langchain_core.callbacks.manager import CallbackManagerForLLMRun`
- `langchain_core.language_models.llms import LLM`
- `pydantic import model_validator`
- `typing_extensions import override`

#### Classes

This file defines the following classes:

- `FakeLLM`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/llms/fake_llm.py](../../../../../libs/langchain/tests/unit_tests/llms/fake_llm.py)
- **Keyword Index**: [fake_llm.py_kw.md](./fake_llm.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

