# Documentation: schemas.py

## File Metadata

- **Path**: `libs/core/langchain_core/tracers/schemas.py`
- **Type**: .py
- **Size**: 191 bytes
- **Lines**: 15

## Original Source

```py
"""Schemas for tracers."""

from __future__ import annotations

from langsmith import RunTree

# Begin V2 API Schemas


Run = RunTree  # For backwards compatibility

__all__ = [
    "Run",
]

```

## Overview

This is a Python source file: `schemas.py`

- Imports external modules

### Module Documentation

Schemas for tracers.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_schemas.py` or `libs_core_langchain_core_tracers_schemas_test.py`
