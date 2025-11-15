# Documentation: cross_encoder.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/document_compressors/cross_encoder.py`
- **Type**: .py
- **Size**: 362 bytes
- **Lines**: 17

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

## Overview

This is a Python source file: `cross_encoder.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Interface for cross encoder models.

## Detailed Analysis

### Classes

#### `BaseCrossEncoder`
- Inherits from: `ABC`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_cross_encoder.py` or `libs_langchain_langchain_classic_retrievers_document_compressors_cross_encoder_test.py`
