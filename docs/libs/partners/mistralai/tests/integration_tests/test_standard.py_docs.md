# File Documentation: libs/partners/mistralai/tests/integration_tests/test_standard.py

## File Metadata

- **Path**: `libs/partners/mistralai/tests/integration_tests/test_standard.py`
- **Filename**: `test_standard.py`
- **Extension**: `.py`
- **Size**: 896 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/mistralai/tests/integration_tests/test_standard.py`.

## Original Source

```py
"""Standard LangChain interface tests."""

import pytest
from langchain_core.language_models import BaseChatModel
from langchain_tests.integration_tests import (  # type: ignore[import-not-found]
    ChatModelIntegrationTests,  # type: ignore[import-not-found]
)

from langchain_mistralai import ChatMistralAI


class TestMistralStandard(ChatModelIntegrationTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatMistralAI

    @property
    def chat_model_params(self) -> dict:
        return {"model": "mistral-large-latest", "temperature": 0}

    @property
    def supports_json_mode(self) -> bool:
        return True

    @pytest.mark.xfail(reason=("MistralAI inconsistently fails to return valid fields"))
    def test_structured_output_pydantic_2_v1(self, model: BaseChatModel) -> None:
        super().test_structured_output_pydantic_2_v1(model)

```

## High-Level Overview

**File**: `libs/partners/mistralai/tests/integration_tests/test_standard.py`

This file contains 28 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.language_models import BaseChatModel`
- `langchain_tests.integration_tests import (  # type: ignore[import-not-found]`
- `langchain_mistralai import ChatMistralAI`

#### Classes

This file defines the following classes:

- `TestMistralStandard`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/mistralai/tests/integration_tests/test_standard.py](../../../../../libs/partners/mistralai/tests/integration_tests/test_standard.py)
- **Keyword Index**: [test_standard.py_kw.md](./test_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

