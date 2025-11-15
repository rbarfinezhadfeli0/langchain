# Documentation: check_imports.py

## File Metadata

- **Path**: `libs/partners/exa/scripts/check_imports.py`
- **Type**: .py
- **Size**: 497 bytes
- **Lines**: 20

## Original Source

```py
"""Check that the given files can be imported."""

import sys
import traceback
from importlib.machinery import SourceFileLoader

if __name__ == "__main__":
    files = sys.argv[1:]
    has_failure = False
    for file in files:
        try:
            SourceFileLoader("x", file).load_module()
        except Exception:
            has_failure = True
            print(file)  # noqa: T201
            traceback.print_exc()
            print()  # noqa: T201

    sys.exit(1 if has_failure else 0)

```

## Overview

This is a Python source file: `check_imports.py`

- Imports external modules

### Module Documentation

Check that the given files can be imported.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_check_imports.py` or `libs_partners_exa_scripts_check_imports_test.py`
