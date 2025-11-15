# File Documentation: libs/core/langchain_core/outputs/run_info.py

## File Metadata

- **Path**: `libs/core/langchain_core/outputs/run_info.py`
- **Filename**: `run_info.py`
- **Extension**: `.py`
- **Size**: 594 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/langchain_core/outputs/run_info.py`.

## Original Source

```py
"""RunInfo class."""

from __future__ import annotations

from uuid import UUID

from pydantic import BaseModel


class RunInfo(BaseModel):
    """Class that contains metadata for a single execution of a Chain or model.

    Defined for backwards compatibility with older versions of langchain_core.

    This model will likely be deprecated in the future.

    Users can acquire the run_id information from callbacks or via run_id
    information present in the astream_event API (depending on the use case).
    """

    run_id: UUID
    """A unique identifier for the model or chain run."""

```

## High-Level Overview

**File**: `libs/core/langchain_core/outputs/run_info.py`

This file contains 23 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `uuid import UUID`
- `pydantic import BaseModel`

#### Classes

This file defines the following classes:

- `RunInfo`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/core/langchain_core/outputs/run_info.py](../../../../libs/core/langchain_core/outputs/run_info.py)
- **Keyword Index**: [run_info.py_kw.md](./run_info.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

