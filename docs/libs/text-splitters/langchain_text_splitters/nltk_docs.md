# Documentation: nltk.py

## File Metadata

- **Path**: `libs/text-splitters/langchain_text_splitters/nltk.py`
- **Type**: .py
- **Size**: 1973 bytes
- **Lines**: 60

## Original Source

```py
"""NLTK text splitter."""

from __future__ import annotations

from typing import Any

from langchain_text_splitters.base import TextSplitter

try:
    import nltk

    _HAS_NLTK = True
except ImportError:
    _HAS_NLTK = False


class NLTKTextSplitter(TextSplitter):
    """Splitting text using NLTK package."""

    def __init__(
        self,
        separator: str = "\n\n",
        language: str = "english",
        *,
        use_span_tokenize: bool = False,
        **kwargs: Any,
    ) -> None:
        """Initialize the NLTK splitter."""
        super().__init__(**kwargs)
        self._separator = separator
        self._language = language
        self._use_span_tokenize = use_span_tokenize
        if self._use_span_tokenize and self._separator:
            msg = "When use_span_tokenize is True, separator should be ''"
            raise ValueError(msg)
        if not _HAS_NLTK:
            msg = "NLTK is not installed, please install it with `pip install nltk`."
            raise ImportError(msg)
        if self._use_span_tokenize:
            self._tokenizer = nltk.tokenize._get_punkt_tokenizer(self._language)  # noqa: SLF001
        else:
            self._tokenizer = nltk.tokenize.sent_tokenize

    def split_text(self, text: str) -> list[str]:
        """Split incoming text and return chunks."""
        # First we naively split the large input into a bunch of smaller ones.
        if self._use_span_tokenize:
            spans = list(self._tokenizer.span_tokenize(text))
            splits = []
            for i, (start, end) in enumerate(spans):
                if i > 0:
                    prev_end = spans[i - 1][1]
                    sentence = text[prev_end:start] + text[start:end]
                else:
                    sentence = text[start:end]
                splits.append(sentence)
        else:
            splits = self._tokenizer(text, language=self._language)
        return self._merge_splits(splits, self._separator)

```

## Overview

This is a Python source file: `nltk.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

NLTK text splitter.

## Detailed Analysis

### Classes

#### `NLTKTextSplitter`
- Inherits from: `TextSplitter`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_nltk.py` or `libs_text-splitters_langchain_text_splitters_nltk_test.py`
