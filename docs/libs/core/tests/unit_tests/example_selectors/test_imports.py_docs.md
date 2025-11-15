# File Documentation: libs/core/tests/unit_tests/example_selectors/test_imports.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/example_selectors/test_imports.py`
- **Filename**: `test_imports.py`
- **Extension**: `.py`
- **Size**: 318 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/example_selectors/test_imports.py`.

## Original Source

```py
from langchain_core.example_selectors import __all__

EXPECTED_ALL = [
    "BaseExampleSelector",
    "LengthBasedExampleSelector",
    "MaxMarginalRelevanceExampleSelector",
    "SemanticSimilarityExampleSelector",
    "sorted_values",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/example_selectors/test_imports.py`

This file contains 14 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.example_selectors import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/core/tests/unit_tests/example_selectors/test_imports.py](../../../../../libs/core/tests/unit_tests/example_selectors/test_imports.py)
- **Keyword Index**: [test_imports.py_kw.md](./test_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

