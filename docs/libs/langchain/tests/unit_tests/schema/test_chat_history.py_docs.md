# File Documentation: libs/langchain/tests/unit_tests/schema/test_chat_history.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/test_chat_history.py`
- **Filename**: `test_chat_history.py`
- **Extension**: `.py`
- **Size**: 180 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/schema/test_chat_history.py`.

## Original Source

```py
from langchain_classic.schema.chat_history import __all__

EXPECTED_ALL = ["BaseChatMessageHistory"]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/schema/test_chat_history.py`

This file contains 8 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.schema.chat_history import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/schema/test_chat_history.py](../../../../../libs/langchain/tests/unit_tests/schema/test_chat_history.py)
- **Keyword Index**: [test_chat_history.py_kw.md](./test_chat_history.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

