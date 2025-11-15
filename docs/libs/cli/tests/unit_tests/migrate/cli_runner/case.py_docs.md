# File Documentation: libs/cli/tests/unit_tests/migrate/cli_runner/case.py

## File Metadata

- **Path**: `libs/cli/tests/unit_tests/migrate/cli_runner/case.py`
- **Filename**: `case.py`
- **Extension**: `.py`
- **Size**: 273 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/tests/unit_tests/migrate/cli_runner/case.py`.

## Original Source

```py
from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .file import File
    from .folder import Folder


@dataclass
class Case:
    source: Folder | File
    expected: Folder | File
    name: str

```

## High-Level Overview

**File**: `libs/cli/tests/unit_tests/migrate/cli_runner/case.py`

This file contains 16 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `dataclasses import dataclass`
- `typing import TYPE_CHECKING`

#### Classes

This file defines the following classes:

- `Case`

## Related Files

- **Source**: [libs/cli/tests/unit_tests/migrate/cli_runner/case.py](../../../../../../libs/cli/tests/unit_tests/migrate/cli_runner/case.py)
- **Keyword Index**: [case.py_kw.md](./case.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

