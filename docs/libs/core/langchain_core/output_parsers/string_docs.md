# Documentation: string.py

## File Metadata

- **Path**: `libs/core/langchain_core/output_parsers/string.py`
- **Type**: .py
- **Size**: 969 bytes
- **Lines**: 38

## Original Source

```py
"""String output parser."""

from typing_extensions import override

from langchain_core.output_parsers.transform import BaseTransformOutputParser


class StrOutputParser(BaseTransformOutputParser[str]):
    """OutputParser that parses `LLMResult` into the top likely string."""

    @classmethod
    def is_lc_serializable(cls) -> bool:
        """`StrOutputParser` is serializable.

        Returns:
            `True`
        """
        return True

    @classmethod
    def get_lc_namespace(cls) -> list[str]:
        """Get the namespace of the LangChain object.

        Returns:
            `["langchain", "schema", "output_parser"]`
        """
        return ["langchain", "schema", "output_parser"]

    @property
    def _type(self) -> str:
        """Return the output parser type for serialization."""
        return "default"

    @override
    def parse(self, text: str) -> str:
        """Returns the input text with no changes."""
        return text

```

## Overview

This is a Python source file: `string.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

String output parser.

## Detailed Analysis

### Classes

#### `StrOutputParser`
- Inherits from: `BaseTransformOutputParser[str]`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_string.py` or `libs_core_langchain_core_output_parsers_string_test.py`
