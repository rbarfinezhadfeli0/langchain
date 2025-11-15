# Documentation: test_pydantic_imports.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/test_pydantic_imports.py`
- **Type**: .py
- **Size**: 832 bytes
- **Lines**: 25

## Original Source

```py
import importlib
from pathlib import Path

from pydantic import BaseModel


def test_all_models_built() -> None:
    for path in Path("../core/langchain_core/").glob("*"):
        module_name = path.stem
        if (
            not module_name.startswith(".")
            and path.suffix != ".typed"
            and module_name != "pydantic_v1"
        ):
            module = importlib.import_module("langchain_core." + module_name)
            all_ = getattr(module, "__all__", [])
            for attr_name in all_:
                attr = getattr(module, attr_name)
                try:
                    if issubclass(attr, BaseModel):
                        assert attr.__pydantic_complete__ is True
                except TypeError:
                    # This is expected for non-class attributes
                    pass

```

## Overview

This is a Python source file: `test_pydantic_imports.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_all_models_built()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
