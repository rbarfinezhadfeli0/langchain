# File Documentation: libs/langchain/tests/unit_tests/schema/runnable/test_history.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/runnable/test_history.py`
- **Filename**: `test_history.py`
- **Extension**: `.py`
- **Size**: 262 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/schema/runnable/test_history.py`.

## Original Source

```py
from langchain_classic.schema.runnable.history import __all__

EXPECTED_ALL = [
    "RunnableWithMessageHistory",
    "GetSessionHistoryCallable",
    "MessagesOrDictWithMessages",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/schema/runnable/test_history.py`

This file contains 12 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.schema.runnable.history import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/schema/runnable/test_history.py](../../../../../../libs/langchain/tests/unit_tests/schema/runnable/test_history.py)
- **Keyword Index**: [test_history.py_kw.md](./test_history.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

