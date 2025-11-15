# File Documentation: libs/core/langchain_core/utils/usage.py

## File Metadata

- **Path**: `libs/core/langchain_core/utils/usage.py`
- **Filename**: `usage.py`
- **Extension**: `.py`
- **Size**: 1,211 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/utils/usage.py`.

## Original Source

```py
"""Usage utilities."""

from collections.abc import Callable


def _dict_int_op(
    left: dict,
    right: dict,
    op: Callable[[int, int], int],
    *,
    default: int = 0,
    depth: int = 0,
    max_depth: int = 100,
) -> dict:
    if depth >= max_depth:
        msg = f"{max_depth=} exceeded, unable to combine dicts."
        raise ValueError(msg)
    combined: dict = {}
    for k in set(left).union(right):
        if isinstance(left.get(k, default), int) and isinstance(
            right.get(k, default), int
        ):
            combined[k] = op(left.get(k, default), right.get(k, default))
        elif isinstance(left.get(k, {}), dict) and isinstance(right.get(k, {}), dict):
            combined[k] = _dict_int_op(
                left.get(k, {}),
                right.get(k, {}),
                op,
                default=default,
                depth=depth + 1,
                max_depth=max_depth,
            )
        else:
            types = [type(d[k]) for d in (left, right) if k in d]
            msg = (
                f"Unknown value types: {types}. Only dict and int values are supported."
            )
            raise ValueError(msg)  # noqa: TRY004
    return combined

```

## High-Level Overview

**File**: `libs/core/langchain_core/utils/usage.py`

This file contains 40 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Callable`

#### Functions

This file defines the following functions:

- `_dict_int_op(
    left: dict,
    right: dict,
    op: Callable[[int, int], int],
    *,
    default: int = 0,
    depth: int = 0,
    max_depth: int = 100,
)`

## Related Files

- **Source**: [libs/core/langchain_core/utils/usage.py](../../../../libs/core/langchain_core/utils/usage.py)
- **Keyword Index**: [usage.py_kw.md](./usage.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

