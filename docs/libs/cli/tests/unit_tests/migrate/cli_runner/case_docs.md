# Documentation: case.py

## File Metadata

- **Path**: `libs/cli/tests/unit_tests/migrate/cli_runner/case.py`
- **Type**: .py
- **Size**: 273 bytes
- **Lines**: 16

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

## Overview

This is a Python source file: `case.py`

- Contains class definitions
- Imports external modules

## Detailed Analysis

### Classes

#### `Case`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_case.py` or `libs_cli_tests_unit_tests_migrate_cli_runner_case_test.py`
