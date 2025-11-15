# File Documentation: libs/text-splitters/langchain_text_splitters/__init__.py

## File Metadata

- **Path**: `libs/text-splitters/langchain_text_splitters/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 1,981 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/text-splitters/langchain_text_splitters/__init__.py`.

## Original Source

```py
"""Text Splitters are classes for splitting text.

!!! note
    `MarkdownHeaderTextSplitter` and `HTMLHeaderTextSplitter` do not derive from
    `TextSplitter`.
"""

from langchain_text_splitters.base import (
    Language,
    TextSplitter,
    Tokenizer,
    TokenTextSplitter,
    split_text_on_tokens,
)
from langchain_text_splitters.character import (
    CharacterTextSplitter,
    RecursiveCharacterTextSplitter,
)
from langchain_text_splitters.html import (
    ElementType,
    HTMLHeaderTextSplitter,
    HTMLSectionSplitter,
    HTMLSemanticPreservingSplitter,
)
from langchain_text_splitters.json import RecursiveJsonSplitter
from langchain_text_splitters.jsx import JSFrameworkTextSplitter
from langchain_text_splitters.konlpy import KonlpyTextSplitter
from langchain_text_splitters.latex import LatexTextSplitter
from langchain_text_splitters.markdown import (
    ExperimentalMarkdownSyntaxTextSplitter,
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
    "ExperimentalMarkdownSyntaxTextSplitter",
    "HTMLHeaderTextSplitter",
    "HTMLSectionSplitter",
    "HTMLSemanticPreservingSplitter",
    "HeaderType",
    "JSFrameworkTextSplitter",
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

**File**: `libs/text-splitters/langchain_text_splitters/__init__.py`

This file contains 69 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_text_splitters.base import (`
- `langchain_text_splitters.character import (`
- `langchain_text_splitters.html import (`
- `langchain_text_splitters.json import RecursiveJsonSplitter`
- `langchain_text_splitters.jsx import JSFrameworkTextSplitter`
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

- **Source**: [libs/text-splitters/langchain_text_splitters/__init__.py](../../../libs/text-splitters/langchain_text_splitters/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

