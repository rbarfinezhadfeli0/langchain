# File Documentation: libs/partners/xai/tests/unit_tests/test_chat_models_standard.py

## File Metadata

- **Path**: `libs/partners/xai/tests/unit_tests/test_chat_models_standard.py`
- **Filename**: `test_chat_models_standard.py`
- **Extension**: `.py`
- **Size**: 891 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/xai/tests/unit_tests/test_chat_models_standard.py`.

## Original Source

```py
"""Standard LangChain interface tests"""

from langchain_core.language_models import BaseChatModel
from langchain_tests.unit_tests import (  # type: ignore[import-not-found]
    ChatModelUnitTests,  # type: ignore[import-not-found]
)

from langchain_xai import ChatXAI

MODEL_NAME = "grok-4"


class TestXAIStandard(ChatModelUnitTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatXAI

    @property
    def chat_model_params(self) -> dict:
        return {"model": MODEL_NAME}

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        return (
            {
                "XAI_API_KEY": "api_key",
            },
            {
                "model": MODEL_NAME,
            },
            {
                "xai_api_key": "api_key",
                "xai_api_base": "https://api.x.ai/v1/",
            },
        )

```

## High-Level Overview

**File**: `libs/partners/xai/tests/unit_tests/test_chat_models_standard.py`

This file contains 36 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.language_models import BaseChatModel`
- `langchain_tests.unit_tests import (  # type: ignore[import-not-found]`
- `langchain_xai import ChatXAI`

#### Classes

This file defines the following classes:

- `TestXAIStandard`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/xai/tests/unit_tests/test_chat_models_standard.py](../../../../../libs/partners/xai/tests/unit_tests/test_chat_models_standard.py)
- **Keyword Index**: [test_chat_models_standard.py_kw.md](./test_chat_models_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

