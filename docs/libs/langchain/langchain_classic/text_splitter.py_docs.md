# File Documentation: libs/langchain/langchain_classic/text_splitter.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/text_splitter.py`
- **Filename**: `text_splitter.py`
- **Extension**: `.py`
- **Size**: 1,554 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/text_splitter.py`.

## Original Source

```py
"""Kept for backwards compatibility."""

from langchain_text_splitters import (
    Language,
    RecursiveCharacterTextSplitter,
    TextSplitter,
    Tokenizer,
    TokenTextSplitter,
)
from langchain_text_splitters.base import split_text_on_tokens
from langchain_text_splitters.character import CharacterTextSplitter
from langchain_text_splitters.html import ElementType, HTMLHeaderTextSplitter
from langchain_text_splitters.json import RecursiveJsonSplitter
from langchain_text_splitters.konlpy import KonlpyTextSplitter
from langchain_text_splitters.latex import LatexTextSplitter
from langchain_text_splitters.markdown import (
    HeaderType,
    LineType,
    MarkdownHeaderTextSplitter,
    MarkdownTextSplitter,
)
from langchain_text_splitters.nltk import NLTKTextSplitter
from langchain_text_splitters.python import PythonCodeTextSplitter
from langchain_text_splitters.sentence_transformers import (
    SentenceTransformersTokenTextSplitter,
)
from langchain_text_splitters.spacy import SpacyTextSplitter

__all__ = [
    "CharacterTextSplitter",
    "ElementType",
    "HTMLHeaderTextSplitter",
    "HeaderType",
    "KonlpyTextSplitter",
    "Language",
    "LatexTextSplitter",
    "LineType",
    "MarkdownHeaderTextSplitter",
    "MarkdownTextSplitter",
    "NLTKTextSplitter",
    "PythonCodeTextSplitter",
    "RecursiveCharacterTextSplitter",
    "RecursiveJsonSplitter",
    "SentenceTransformersTokenTextSplitter",
    "SpacyTextSplitter",
    "TextSplitter",
    "TokenTextSplitter",
    "Tokenizer",
    "split_text_on_tokens",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/text_splitter.py`

This file contains 51 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_text_splitters import (`
- `langchain_text_splitters.base import split_text_on_tokens`
- `langchain_text_splitters.character import CharacterTextSplitter`
- `langchain_text_splitters.html import ElementType, HTMLHeaderTextSplitter`
- `langchain_text_splitters.json import RecursiveJsonSplitter`
- `langchain_text_splitters.konlpy import KonlpyTextSplitter`
- `langchain_text_splitters.latex import LatexTextSplitter`
- `langchain_text_splitters.markdown import (`
- `langchain_text_splitters.nltk import NLTKTextSplitter`
- `langchain_text_splitters.python import PythonCodeTextSplitter`
- `langchain_text_splitters.sentence_transformers import (`
- `langchain_text_splitters.spacy import SpacyTextSplitter`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/text_splitter.py](../../../libs/langchain/langchain_classic/text_splitter.py)
- **Keyword Index**: [text_splitter.py_kw.md](./text_splitter.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

