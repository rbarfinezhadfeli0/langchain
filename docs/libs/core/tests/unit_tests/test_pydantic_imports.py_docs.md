# File Documentation: libs/core/tests/unit_tests/test_pydantic_imports.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/test_pydantic_imports.py`
- **Filename**: `test_pydantic_imports.py`
- **Extension**: `.py`
- **Size**: 832 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/test_pydantic_imports.py`.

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

## High-Level Overview

**File**: `libs/core/tests/unit_tests/test_pydantic_imports.py`

This file contains 25 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `importlib`
- `pathlib import Path`
- `pydantic import BaseModel`

#### Functions

This file defines the following functions:

- `test_all_models_built()`

## Related Files

- **Source**: [libs/core/tests/unit_tests/test_pydantic_imports.py](../../../../libs/core/tests/unit_tests/test_pydantic_imports.py)
- **Keyword Index**: [test_pydantic_imports.py_kw.md](./test_pydantic_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

