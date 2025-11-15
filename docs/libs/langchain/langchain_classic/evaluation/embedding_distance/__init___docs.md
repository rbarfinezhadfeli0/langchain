# Documentation: __init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/evaluation/embedding_distance/__init__.py`
- **Type**: .py
- **Size**: 332 bytes
- **Lines**: 14

## Original Source

```py
"""Evaluators that measure embedding distances."""

from langchain_classic.evaluation.embedding_distance.base import (
    EmbeddingDistance,
    EmbeddingDistanceEvalChain,
    PairwiseEmbeddingDistanceEvalChain,
)

__all__ = [
    "EmbeddingDistance",
    "EmbeddingDistanceEvalChain",
    "PairwiseEmbeddingDistanceEvalChain",
]

```

## Overview

This is a Python source file: `__init__.py`

- Imports external modules

### Module Documentation

Evaluators that measure embedding distances.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test___init__.py` or `libs_langchain_langchain_classic_evaluation_embedding_distance___init___test.py`
