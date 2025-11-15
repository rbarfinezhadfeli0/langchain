# File Documentation: libs/langchain/tests/unit_tests/test_utils.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/test_utils.py`
- **Filename**: `test_utils.py`
- **Extension**: `.py`
- **Size**: 414 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/test_utils.py`.

## Original Source

```py
import re

import pytest
from langchain_core.utils import check_package_version


def test_check_package_version_pass() -> None:
    check_package_version("PyYAML", gte_version="5.4.1")


def test_check_package_version_fail() -> None:
    with pytest.raises(
        ValueError, match=re.escape("Expected PyYAML version to be < 5.4.1. Received ")
    ):
        check_package_version("PyYAML", lt_version="5.4.1")

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/test_utils.py`

This file contains 16 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `re`
- `pytest`
- `langchain_core.utils import check_package_version`

#### Functions

This file defines the following functions:

- `test_check_package_version_pass()`
- `test_check_package_version_fail()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/test_utils.py](../../../../libs/langchain/tests/unit_tests/test_utils.py)
- **Keyword Index**: [test_utils.py_kw.md](./test_utils.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

