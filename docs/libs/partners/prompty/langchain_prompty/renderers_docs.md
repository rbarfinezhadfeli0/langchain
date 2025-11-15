# Documentation: renderers.py

## File Metadata

- **Path**: `libs/partners/prompty/langchain_prompty/renderers.py`
- **Type**: .py
- **Size**: 572 bytes
- **Lines**: 18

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

## Overview

This is a Python source file: `renderers.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Render a mustache template.

## Detailed Analysis

### Classes

#### `MustacheRenderer`
- Inherits from: `Invoker`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_renderers.py` or `libs_partners_prompty_langchain_prompty_renderers_test.py`
