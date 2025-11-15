# File Documentation: libs/text-splitters/langchain_text_splitters/konlpy.py

## File Metadata

- **Path**: `libs/text-splitters/langchain_text_splitters/konlpy.py`
- **Filename**: `konlpy.py`
- **Extension**: `.py`
- **Size**: 1,049 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/text-splitters/langchain_text_splitters/konlpy.py`.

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

## High-Level Overview

**File**: `libs/text-splitters/langchain_text_splitters/konlpy.py`

This file contains 43 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `typing import Any`
- `langchain_text_splitters.base import TextSplitter`

#### Classes

This file defines the following classes:

- `KonlpyTextSplitter`

#### Documentation

This file contains 5 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/text-splitters/langchain_text_splitters/konlpy.py](../../../libs/text-splitters/langchain_text_splitters/konlpy.py)
- **Keyword Index**: [konlpy.py_kw.md](./konlpy.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

