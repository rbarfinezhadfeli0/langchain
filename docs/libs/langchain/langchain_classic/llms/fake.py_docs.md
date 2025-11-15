# File Documentation: libs/langchain/langchain_classic/llms/fake.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/llms/fake.py`
- **Filename**: `fake.py`
- **Extension**: `.py`
- **Size**: 785 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/llms/fake.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.llms.fake import FakeStreamingListLLM
    from langchain_core.language_models import FakeListLLM

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "FakeListLLM": "langchain_community.llms",
    "FakeStreamingListLLM": "langchain_community.llms.fake",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "FakeListLLM",
    "FakeStreamingListLLM",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/llms/fake.py`

This file contains 29 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `typing import TYPE_CHECKING, Any`
- `langchain_classic._api import create_importer`

#### Functions

This file defines the following functions:

- `__getattr__(name: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/llms/fake.py](../../../../libs/langchain/langchain_classic/llms/fake.py)
- **Keyword Index**: [fake.py_kw.md](./fake.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

