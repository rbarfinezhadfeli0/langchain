# File Documentation: libs/core/langchain_core/utils/interactive_env.py

## File Metadata

- **Path**: `libs/core/langchain_core/utils/interactive_env.py`
- **Filename**: `interactive_env.py`
- **Extension**: `.py`
- **Size**: 289 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/utils/interactive_env.py`.

## Original Source

```py
"""Utilities for working with interactive environments."""

import sys


def is_interactive_env() -> bool:
    """Determine if running within IPython or Jupyter.

    Returns:
        True if running in an interactive environment, `False` otherwise.
    """
    return hasattr(sys, "ps2")

```

## High-Level Overview

**File**: `libs/core/langchain_core/utils/interactive_env.py`

This file contains 13 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `sys`

#### Functions

This file defines the following functions:

- `is_interactive_env()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/utils/interactive_env.py](../../../../libs/core/langchain_core/utils/interactive_env.py)
- **Keyword Index**: [interactive_env.py_kw.md](./interactive_env.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

