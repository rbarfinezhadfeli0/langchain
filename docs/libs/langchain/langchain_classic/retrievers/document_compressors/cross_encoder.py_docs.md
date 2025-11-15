# File Documentation: libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder.py`
- **Filename**: `cross_encoder.py`
- **Extension**: `.py`
- **Size**: 362 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder.py`.

## Original Source

```py
from abc import ABC, abstractmethod


class BaseCrossEncoder(ABC):
    """Interface for cross encoder models."""

    @abstractmethod
    def score(self, text_pairs: list[tuple[str, str]]) -> list[float]:
        """Score pairs' similarity.

        Args:
            text_pairs: List of pairs of texts.

        Returns:
            List of scores.
        """

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder.py`

This file contains 17 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `abc import ABC, abstractmethod`

#### Classes

This file defines the following classes:

- `BaseCrossEncoder`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder.py](../../../../../libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder.py)
- **Keyword Index**: [cross_encoder.py_kw.md](./cross_encoder.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

