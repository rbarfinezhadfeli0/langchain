# Documentation: check_imports.py

## File Metadata

- **Path**: `libs/partners/qdrant/scripts/check_imports.py`
- **Type**: .py
- **Size**: 390 bytes
- **Lines**: 16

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

## Overview

This is a Python source file: `check_imports.py`

- Imports external modules

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_check_imports.py` or `libs_partners_qdrant_scripts_check_imports_test.py`
