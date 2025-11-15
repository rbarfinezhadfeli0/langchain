# File Documentation: libs/cli/tests/unit_tests/migrate/generate/test_utils.py

## File Metadata

- **Path**: `libs/cli/tests/unit_tests/migrate/generate/test_utils.py`
- **Filename**: `test_utils.py`
- **Extension**: `.py`
- **Size**: 214 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/tests/unit_tests/migrate/generate/test_utils.py`.

## Original Source

```py
from langchain_cli.namespaces.migrate.generate.utils import PKGS_ROOT


def test_root() -> None:
    if PKGS_ROOT.name != "libs":
        msg = "Expected PKGS_ROOT.name to be 'libs'."
        raise ValueError(msg)

```

## High-Level Overview

**File**: `libs/cli/tests/unit_tests/migrate/generate/test_utils.py`

This file contains 8 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_cli.namespaces.migrate.generate.utils import PKGS_ROOT`

#### Functions

This file defines the following functions:

- `test_root()`

## Related Files

- **Source**: [libs/cli/tests/unit_tests/migrate/generate/test_utils.py](../../../../../../libs/cli/tests/unit_tests/migrate/generate/test_utils.py)
- **Keyword Index**: [test_utils.py_kw.md](./test_utils.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

