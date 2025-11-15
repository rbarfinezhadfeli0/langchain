# File Documentation: libs/partners/prompty/langchain_prompty/renderers.py

## File Metadata

- **Path**: `libs/partners/prompty/langchain_prompty/renderers.py`
- **Filename**: `renderers.py`
- **Extension**: `.py`
- **Size**: 572 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/prompty/langchain_prompty/renderers.py`.

## Original Source

```py
from langchain_core.utils import mustache
from pydantic import BaseModel

from .core import Invoker, Prompty, SimpleModel


class MustacheRenderer(Invoker):
    """Render a mustache template."""

    def __init__(self, prompty: Prompty) -> None:
        self.prompty = prompty

    def invoke(self, data: BaseModel) -> BaseModel:
        if not isinstance(data, SimpleModel):
            raise ValueError("Expected data to be an instance of SimpleModel")
        generated = mustache.render(self.prompty.content, data.item)
        return SimpleModel[str](item=generated)

```

## High-Level Overview

**File**: `libs/partners/prompty/langchain_prompty/renderers.py`

This file contains 18 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.utils import mustache`
- `pydantic import BaseModel`
- `.core import Invoker, Prompty, SimpleModel`

#### Classes

This file defines the following classes:

- `MustacheRenderer`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/prompty/langchain_prompty/renderers.py](../../../../libs/partners/prompty/langchain_prompty/renderers.py)
- **Keyword Index**: [renderers.py_kw.md](./renderers.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

