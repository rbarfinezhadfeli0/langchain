# File Documentation: libs/core/tests/unit_tests/test_setup.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/test_setup.py`
- **Filename**: `test_setup.py`
- **Extension**: `.py`
- **Size**: 435 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/test_setup.py`.

## Original Source

```py
import time

import pytest
from blockbuster import BlockingError

from langchain_core import sys_info


async def test_blockbuster_setup() -> None:
    """Check if blockbuster is correctly setup."""
    # Blocking call outside of langchain_core is allowed.
    time.sleep(0.01)  # noqa: ASYNC251
    with pytest.raises(BlockingError):
        # Blocking call from langchain_core raises BlockingError.
        sys_info.print_sys_info()

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/test_setup.py`

This file contains 16 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `time`
- `pytest`
- `blockbuster import BlockingError`
- `langchain_core import sys_info`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/tests/unit_tests/test_setup.py](../../../../libs/core/tests/unit_tests/test_setup.py)
- **Keyword Index**: [test_setup.py_kw.md](./test_setup.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

