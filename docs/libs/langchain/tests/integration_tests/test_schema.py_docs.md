# File Documentation: libs/langchain/tests/integration_tests/test_schema.py

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/test_schema.py`
- **Filename**: `test_schema.py`
- **Extension**: `.py`
- **Size**: 755 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/integration_tests/test_schema.py`.

## Original Source

```py
"""Test formatting functionality."""

from langchain_core.language_models.base import _get_token_ids_default_method


class TestTokenCountingWithGPT2Tokenizer:
    def test_tokenization(self) -> None:
        # Check that the tokenization is consistent with the GPT-2 tokenizer
        assert _get_token_ids_default_method("This is a test") == [1212, 318, 257, 1332]

    def test_empty_token(self) -> None:
        assert len(_get_token_ids_default_method("")) == 0

    def test_multiple_tokens(self) -> None:
        assert len(_get_token_ids_default_method("a b c")) == 3

    def test_special_tokens(self) -> None:
        # test for consistency when the default tokenizer is changed
        assert len(_get_token_ids_default_method("a:b_c d")) == 6

```

## High-Level Overview

**File**: `libs/langchain/tests/integration_tests/test_schema.py`

This file contains 20 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.language_models.base import _get_token_ids_default_method`

#### Classes

This file defines the following classes:

- `TestTokenCountingWithGPT2Tokenizer`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/integration_tests/test_schema.py](../../../../libs/langchain/tests/integration_tests/test_schema.py)
- **Keyword Index**: [test_schema.py_kw.md](./test_schema.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

