# File Documentation: libs/partners/qdrant/scripts/check_imports.py

## File Metadata

- **Path**: `libs/partners/qdrant/scripts/check_imports.py`
- **Filename**: `check_imports.py`
- **Extension**: `.py`
- **Size**: 390 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/qdrant/scripts/check_imports.py`.

## Original Source

```py
import sys
import traceback
from importlib.machinery import SourceFileLoader

if __name__ == "__main__":
    files = sys.argv[1:]
    has_failure = False
    for file in files:
        try:
            SourceFileLoader("x", file).load_module()
        except Exception:  # noqa: BLE001
            has_failure = True
            traceback.print_exc()

    sys.exit(1 if has_failure else 0)

```

## High-Level Overview

**File**: `libs/partners/qdrant/scripts/check_imports.py`

This file contains 16 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `sys`
- `traceback`
- `importlib.machinery import SourceFileLoader`

## Related Files

- **Source**: [libs/partners/qdrant/scripts/check_imports.py](../../../../libs/partners/qdrant/scripts/check_imports.py)
- **Keyword Index**: [check_imports.py_kw.md](./check_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

