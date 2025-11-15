# Documentation: schema.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/query_constructor/schema.py`
- **Type**: .py
- **Size**: 277 bytes
- **Lines**: 15

## Original Source

```py
from pydantic import BaseModel, ConfigDict


class AttributeInfo(BaseModel):
    """Information about a data source attribute."""

    name: str
    description: str
    type: str

    model_config = ConfigDict(
        arbitrary_types_allowed=True,
        frozen=True,
    )

```

## Overview

This is a Python source file: `schema.py`

- Contains class definitions
- Imports external modules

### Module Documentation

Information about a data source attribute.

## Detailed Analysis

### Classes

#### `AttributeInfo`
- Inherits from: `BaseModel`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_schema.py` or `libs_langchain_langchain_classic_chains_query_constructor_schema_test.py`
