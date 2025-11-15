# File Documentation: libs/core/tests/unit_tests/_api/test_imports.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/_api/test_imports.py`
- **Filename**: `test_imports.py`
- **Extension**: `.py`
- **Size**: 472 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/_api/test_imports.py`.

## Original Source

```py
from langchain_core._api import __all__

EXPECTED_ALL = [
    "beta",
    "deprecated",
    "LangChainBetaWarning",
    "LangChainDeprecationWarning",
    "suppress_langchain_beta_warning",
    "surface_langchain_beta_warnings",
    "suppress_langchain_deprecation_warning",
    "surface_langchain_deprecation_warnings",
    "warn_deprecated",
    "as_import_path",
    "get_relative_path",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/_api/test_imports.py`

This file contains 20 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core._api import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/core/tests/unit_tests/_api/test_imports.py](../../../../../libs/core/tests/unit_tests/_api/test_imports.py)
- **Keyword Index**: [test_imports.py_kw.md](./test_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

