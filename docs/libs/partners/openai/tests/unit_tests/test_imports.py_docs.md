# File Documentation: libs/partners/openai/tests/unit_tests/test_imports.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/test_imports.py`
- **Filename**: `test_imports.py`
- **Extension**: `.py`
- **Size**: 288 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/openai/tests/unit_tests/test_imports.py`.

## Original Source

```py
from langchain_openai import __all__

EXPECTED_ALL = [
    "OpenAI",
    "ChatOpenAI",
    "OpenAIEmbeddings",
    "AzureOpenAI",
    "AzureChatOpenAI",
    "AzureOpenAIEmbeddings",
    "custom_tool",
]


def test_all_imports() -> None:
    assert sorted(EXPECTED_ALL) == sorted(__all__)

```

## High-Level Overview

**File**: `libs/partners/openai/tests/unit_tests/test_imports.py`

This file contains 16 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_openai import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/partners/openai/tests/unit_tests/test_imports.py](../../../../../libs/partners/openai/tests/unit_tests/test_imports.py)
- **Keyword Index**: [test_imports.py_kw.md](./test_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

