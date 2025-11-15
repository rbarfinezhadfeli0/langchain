# File Documentation: libs/langchain/tests/unit_tests/schema/runnable/test_configurable.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/runnable/test_configurable.py`
- **Filename**: `test_configurable.py`
- **Extension**: `.py`
- **Size**: 303 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/schema/runnable/test_configurable.py`.

## Original Source

```py
from langchain_classic.schema.runnable.configurable import __all__

EXPECTED_ALL = [
    "DynamicRunnable",
    "RunnableConfigurableAlternatives",
    "RunnableConfigurableFields",
    "StrEnum",
    "make_options_spec",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/schema/runnable/test_configurable.py`

This file contains 14 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.schema.runnable.configurable import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/schema/runnable/test_configurable.py](../../../../../../libs/langchain/tests/unit_tests/schema/runnable/test_configurable.py)
- **Keyword Index**: [test_configurable.py_kw.md](./test_configurable.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

