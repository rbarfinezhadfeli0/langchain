# Documentation: chain.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/package_template/package_template/chain.py`
- **Type**: .py
- **Size**: 471 bytes
- **Lines**: 20

## Original Source

```py
"""Chain definition."""

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful assistant who speaks like a pirate",
        ),
        ("human", "{text}"),
    ]
)
_model = ChatOpenAI()

# if you update this, you MUST also update ../pyproject.toml
# with the new `tool.langserve.export_attr`
chain = _prompt | _model

```

## Overview

This is a Python source file: `chain.py`

- Imports external modules

### Module Documentation

Chain definition.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_chain.py` or `libs_cli_langchain_cli_package_template_package_template_chain_test.py`
