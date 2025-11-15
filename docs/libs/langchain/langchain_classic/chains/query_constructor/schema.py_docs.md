# File Documentation: libs/langchain/langchain_classic/chains/query_constructor/schema.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/query_constructor/schema.py`
- **Filename**: `schema.py`
- **Extension**: `.py`
- **Size**: 277 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/query_constructor/schema.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/query_constructor/schema.py`

This file contains 15 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pydantic import BaseModel, ConfigDict`

#### Classes

This file defines the following classes:

- `AttributeInfo`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/query_constructor/schema.py](../../../../../libs/langchain/langchain_classic/chains/query_constructor/schema.py)
- **Keyword Index**: [schema.py_kw.md](./schema.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

