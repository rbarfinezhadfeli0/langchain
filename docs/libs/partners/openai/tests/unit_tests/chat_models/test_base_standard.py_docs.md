# File Documentation: libs/partners/openai/tests/unit_tests/chat_models/test_base_standard.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/chat_models/test_base_standard.py`
- **Filename**: `test_base_standard.py`
- **Extension**: `.py`
- **Size**: 902 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/openai/tests/unit_tests/chat_models/test_base_standard.py`.

## Original Source

```py
"""Standard LangChain interface tests"""

from langchain_core.language_models import BaseChatModel
from langchain_tests.unit_tests import ChatModelUnitTests

from langchain_openai import ChatOpenAI


class TestOpenAIStandard(ChatModelUnitTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatOpenAI

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        return (
            {
                "OPENAI_API_KEY": "api_key",
                "OPENAI_ORG_ID": "org_id",
                "OPENAI_API_BASE": "api_base",
                "OPENAI_PROXY": "https://proxy.com",
            },
            {},
            {
                "openai_api_key": "api_key",
                "openai_organization": "org_id",
                "openai_api_base": "api_base",
                "openai_proxy": "https://proxy.com",
            },
        )

```

## High-Level Overview

**File**: `libs/partners/openai/tests/unit_tests/chat_models/test_base_standard.py`

This file contains 31 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.language_models import BaseChatModel`
- `langchain_tests.unit_tests import ChatModelUnitTests`
- `langchain_openai import ChatOpenAI`

#### Classes

This file defines the following classes:

- `TestOpenAIStandard`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/openai/tests/unit_tests/chat_models/test_base_standard.py](../../../../../../libs/partners/openai/tests/unit_tests/chat_models/test_base_standard.py)
- **Keyword Index**: [test_base_standard.py_kw.md](./test_base_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

