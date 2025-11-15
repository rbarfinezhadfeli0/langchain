# File Documentation: libs/langchain/langchain_classic/callbacks/utils.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/callbacks/utils.py`
- **Filename**: `utils.py`
- **Extension**: `.py`
- **Size**: 1,417 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/callbacks/utils.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.callbacks.utils import (
        BaseMetadataCallbackHandler,
        _flatten_dict,
        flatten_dict,
        hash_string,
        import_pandas,
        import_spacy,
        import_textstat,
        load_json,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "import_spacy": "langchain_community.callbacks.utils",
    "import_pandas": "langchain_community.callbacks.utils",
    "import_textstat": "langchain_community.callbacks.utils",
    "_flatten_dict": "langchain_community.callbacks.utils",
    "flatten_dict": "langchain_community.callbacks.utils",
    "hash_string": "langchain_community.callbacks.utils",
    "load_json": "langchain_community.callbacks.utils",
    "BaseMetadataCallbackHandler": "langchain_community.callbacks.utils",
}

_import_attribute = create_importer(__file__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "BaseMetadataCallbackHandler",
    "_flatten_dict",
    "flatten_dict",
    "hash_string",
    "import_pandas",
    "import_spacy",
    "import_textstat",
    "load_json",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/callbacks/utils.py`

This file contains 49 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/callbacks/utils.py](../../../../libs/langchain/langchain_classic/callbacks/utils.py)
- **Keyword Index**: [utils.py_kw.md](./utils.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

