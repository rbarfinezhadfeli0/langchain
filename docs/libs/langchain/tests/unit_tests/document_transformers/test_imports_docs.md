# Documentation: test_imports.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/document_transformers/test_imports.py`
- **Type**: .py
- **Size**: 536 bytes
- **Lines**: 21

## Original Source

```py
from langchain_classic import document_transformers

EXPECTED_ALL = [
    "BeautifulSoupTransformer",
    "DoctranQATransformer",
    "DoctranTextTranslator",
    "DoctranPropertyExtractor",
    "EmbeddingsClusteringFilter",
    "EmbeddingsRedundantFilter",
    "GoogleTranslateTransformer",
    "get_stateful_documents",
    "LongContextReorder",
    "NucliaTextTransformer",
    "OpenAIMetadataTagger",
    "Html2TextTransformer",
]


def test_all_imports() -> None:
    assert set(document_transformers.__all__) == set(EXPECTED_ALL)

```

## Overview

This is a Python source file: `test_imports.py`

- Contains function definitions
- Imports external modules

## Detailed Analysis

### Functions

#### `test_all_imports()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
