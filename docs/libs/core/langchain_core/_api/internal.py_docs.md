# File Documentation: libs/core/langchain_core/_api/internal.py

## File Metadata

- **Path**: `libs/core/langchain_core/_api/internal.py`
- **Filename**: `internal.py`
- **Extension**: `.py`
- **Size**: 683 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/_api/internal.py`.

## Original Source

```py
import inspect


def is_caller_internal(depth: int = 2) -> bool:
    """Return whether the caller at `depth` of this function is internal."""
    try:
        frame = inspect.currentframe()
    except AttributeError:
        return False
    if frame is None:
        return False
    try:
        for _ in range(depth):
            frame = frame.f_back
            if frame is None:
                return False
        # Directly access the module name from the frame's global variables
        module_globals = frame.f_globals
        caller_module_name = module_globals.get("__name__", "")
        return caller_module_name.startswith("langchain")
    finally:
        del frame

```

## High-Level Overview

**File**: `libs/core/langchain_core/_api/internal.py`

This file contains 23 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `inspect`

#### Functions

This file defines the following functions:

- `is_caller_internal(depth: int = 2)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/_api/internal.py](../../../../libs/core/langchain_core/_api/internal.py)
- **Keyword Index**: [internal.py_kw.md](./internal.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

