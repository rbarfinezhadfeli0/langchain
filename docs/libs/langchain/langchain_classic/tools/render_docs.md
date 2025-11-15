# Documentation: render.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/tools/render.py`
- **Type**: .py
- **Size**: 775 bytes
- **Lines**: 26

## Original Source

```py
"""Different methods for rendering Tools to be passed to LLMs.

Depending on the LLM you are using and the prompting strategy you are using,
you may want Tools to be rendered in a different way.
This module contains various ways to render tools.
"""

# For backwards compatibility
from langchain_core.tools import (
    render_text_description,
    render_text_description_and_args,
)
from langchain_core.utils.function_calling import (
    convert_to_openai_function as format_tool_to_openai_function,
)
from langchain_core.utils.function_calling import (
    convert_to_openai_tool as format_tool_to_openai_tool,
)

__all__ = [
    "format_tool_to_openai_function",
    "format_tool_to_openai_tool",
    "render_text_description",
    "render_text_description_and_args",
]

```

## Overview

This is a Python source file: `render.py`

- Imports external modules

### Module Documentation

Different methods for rendering Tools to be passed to LLMs.

Depending on the LLM you are using and the prompting strategy you are using,
you may want Tools to be rendered in a different way.
This module contains various ways to render tools.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_render.py` or `libs_langchain_langchain_classic_tools_render_test.py`
