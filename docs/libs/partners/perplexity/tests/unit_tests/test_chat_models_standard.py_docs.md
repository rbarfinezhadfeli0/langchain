# File Documentation: libs/partners/perplexity/tests/unit_tests/test_chat_models_standard.py

## File Metadata

- **Path**: `libs/partners/perplexity/tests/unit_tests/test_chat_models_standard.py`
- **Filename**: `test_chat_models_standard.py`
- **Extension**: `.py`
- **Size**: 512 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/perplexity/tests/unit_tests/test_chat_models_standard.py`.

## Original Source

```py
"""Test Perplexity Chat API wrapper."""

from langchain_core.language_models import BaseChatModel
from langchain_tests.unit_tests import ChatModelUnitTests

from langchain_perplexity import ChatPerplexity


class TestPerplexityStandard(ChatModelUnitTests):
    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatPerplexity

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        return ({"PPLX_API_KEY": "api_key"}, {}, {"pplx_api_key": "api_key"})

```

## High-Level Overview

**File**: `libs/partners/perplexity/tests/unit_tests/test_chat_models_standard.py`

This file contains 17 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.language_models import BaseChatModel`
- `langchain_tests.unit_tests import ChatModelUnitTests`
- `langchain_perplexity import ChatPerplexity`

#### Classes

This file defines the following classes:

- `TestPerplexityStandard`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/perplexity/tests/unit_tests/test_chat_models_standard.py](../../../../../libs/partners/perplexity/tests/unit_tests/test_chat_models_standard.py)
- **Keyword Index**: [test_chat_models_standard.py_kw.md](./test_chat_models_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

