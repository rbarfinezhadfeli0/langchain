# Documentation: konlpy.py

## File Metadata

- **Path**: `libs/text-splitters/langchain_text_splitters/konlpy.py`
- **Type**: .py
- **Size**: 1049 bytes
- **Lines**: 43

## Original Source

```py
"""Konlpy text splitter."""

from __future__ import annotations

from typing import Any

from langchain_text_splitters.base import TextSplitter

try:
    import konlpy

    _HAS_KONLPY = True
except ImportError:
    _HAS_KONLPY = False


class KonlpyTextSplitter(TextSplitter):
    """Splitting text using Konlpy package.

    It is good for splitting Korean text.
    """

    def __init__(
        self,
        separator: str = "\n\n",
        **kwargs: Any,
    ) -> None:
        """Initialize the Konlpy text splitter."""
        super().__init__(**kwargs)
        self._separator = separator
        if not _HAS_KONLPY:
            msg = """
                Konlpy is not installed, please install it with
                `pip install konlpy`
                """
            raise ImportError(msg)
        self.kkma = konlpy.tag.Kkma()

    def split_text(self, text: str) -> list[str]:
        """Split incoming text and return chunks."""
        splits = self.kkma.sentences(text)
        return self._merge_splits(splits, self._separator)

```

## Overview

This is a Python source file: `konlpy.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Konlpy text splitter.

## Detailed Analysis

### Classes

#### `KonlpyTextSplitter`
- Inherits from: `TextSplitter`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_konlpy.py` or `libs_text-splitters_langchain_text_splitters_konlpy_test.py`
