# File Documentation: libs/langchain/tests/unit_tests/schema/test_output.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/test_output.py`
- **Filename**: `test_output.py`
- **Extension**: `.py`
- **Size**: 291 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/schema/test_output.py`.

## Original Source

```py
from langchain_classic.schema.output import __all__

EXPECTED_ALL = [
    "ChatGeneration",
    "ChatGenerationChunk",
    "ChatResult",
    "Generation",
    "GenerationChunk",
    "LLMResult",
    "RunInfo",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/schema/test_output.py`

This file contains 16 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.schema.output import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/schema/test_output.py](../../../../../libs/langchain/tests/unit_tests/schema/test_output.py)
- **Keyword Index**: [test_output.py_kw.md](./test_output.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

