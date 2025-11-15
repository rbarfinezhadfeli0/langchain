# File Documentation: libs/partners/groq/tests/unit_tests/test_standard.py

## File Metadata

- **Path**: `libs/partners/groq/tests/unit_tests/test_standard.py`
- **Filename**: `test_standard.py`
- **Extension**: `.py`
- **Size**: 513 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/groq/tests/unit_tests/test_standard.py`.

## Original Source

```py
"""Standard LangChain interface tests."""

from langchain_core.language_models import BaseChatModel
from langchain_tests.unit_tests.chat_models import (
    ChatModelUnitTests,
)

from langchain_groq import ChatGroq


class TestGroqStandard(ChatModelUnitTests):
    """Run ChatGroq on LangChain standard tests."""

    @property
    def chat_model_class(self) -> type[BaseChatModel]:
        return ChatGroq

    @property
    def chat_model_params(self) -> dict:
        return {"model": "llama-3.1-8b-instant"}

```

## High-Level Overview

**File**: `libs/partners/groq/tests/unit_tests/test_standard.py`

This file contains 21 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.language_models import BaseChatModel`
- `langchain_tests.unit_tests.chat_models import (`
- `langchain_groq import ChatGroq`

#### Classes

This file defines the following classes:

- `TestGroqStandard`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/groq/tests/unit_tests/test_standard.py](../../../../../libs/partners/groq/tests/unit_tests/test_standard.py)
- **Keyword Index**: [test_standard.py_kw.md](./test_standard.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

