# File Documentation: libs/langchain/langchain_classic/prompts/example_selector/ngram_overlap.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/prompts/example_selector/ngram_overlap.py`
- **Filename**: `ngram_overlap.py`
- **Extension**: `.py`
- **Size**: 885 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/prompts/example_selector/ngram_overlap.py`.

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.example_selectors.ngram_overlap import (
        NGramOverlapExampleSelector,
        ngram_overlap_score,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
MODULE_LOOKUP = {
    "NGramOverlapExampleSelector": (
        "langchain_community.example_selectors.ngram_overlap"
    ),
    "ngram_overlap_score": "langchain_community.example_selectors.ngram_overlap",
}

_import_attribute = create_importer(__file__, deprecated_lookups=MODULE_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "NGramOverlapExampleSelector",
    "ngram_overlap_score",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/prompts/example_selector/ngram_overlap.py`

This file contains 33 lines of code/content.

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

- **Source**: [libs/langchain/langchain_classic/prompts/example_selector/ngram_overlap.py](../../../../../libs/langchain/langchain_classic/prompts/example_selector/ngram_overlap.py)
- **Keyword Index**: [ngram_overlap.py_kw.md](./ngram_overlap.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

