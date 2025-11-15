# Documentation: test_schema.py

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/test_schema.py`
- **Type**: .py
- **Size**: 755 bytes
- **Lines**: 20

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

## Overview

This is a Python source file: `test_schema.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Test formatting functionality.

## Detailed Analysis

### Classes

#### `TestTokenCountingWithGPT2Tokenizer`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
