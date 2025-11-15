# File Documentation: libs/partners/prompty/langchain_prompty/__init__.py

## File Metadata

- **Path**: `libs/partners/prompty/langchain_prompty/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 390 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/prompty/langchain_prompty/__init__.py`.

## Original Source

```py
from langchain_prompty.core import InvokerFactory
from langchain_prompty.langchain import create_chat_prompt
from langchain_prompty.parsers import PromptyChatParser
from langchain_prompty.renderers import MustacheRenderer

InvokerFactory().register_renderer("mustache", MustacheRenderer)
InvokerFactory().register_parser("prompty.chat", PromptyChatParser)

__all__ = ["create_chat_prompt"]

```

## High-Level Overview

**File**: `libs/partners/prompty/langchain_prompty/__init__.py`

This file contains 10 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_prompty.core import InvokerFactory`
- `langchain_prompty.langchain import create_chat_prompt`
- `langchain_prompty.parsers import PromptyChatParser`
- `langchain_prompty.renderers import MustacheRenderer`

## Related Files

- **Source**: [libs/partners/prompty/langchain_prompty/__init__.py](../../../../libs/partners/prompty/langchain_prompty/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

