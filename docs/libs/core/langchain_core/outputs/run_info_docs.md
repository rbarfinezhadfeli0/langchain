# Documentation: run_info.py

## File Metadata

- **Path**: `libs/core/langchain_core/outputs/run_info.py`
- **Type**: .py
- **Size**: 594 bytes
- **Lines**: 23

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

## Overview

This is a Python source file: `run_info.py`

- Contains class definitions
- Imports external modules

### Module Documentation

RunInfo class.

## Detailed Analysis

### Classes

#### `RunInfo`
- Inherits from: `BaseModel`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_run_info.py` or `libs_core_langchain_core_outputs_run_info_test.py`
