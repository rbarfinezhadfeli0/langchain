# Documentation: regex.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/output_parsers/regex.py`
- **Type**: .py
- **Size**: 1190 bytes
- **Lines**: 41

## Original Source

```py
from __future__ import annotations

import re

from langchain_core.output_parsers import BaseOutputParser
from typing_extensions import override


class RegexParser(BaseOutputParser[dict[str, str]]):
    """Parse the output of an LLM call using a regex."""

    @classmethod
    @override
    def is_lc_serializable(cls) -> bool:
        return True

    regex: str
    """The regex to use to parse the output."""
    output_keys: list[str]
    """The keys to use for the output."""
    default_output_key: str | None = None
    """The default key to use for the output."""

    @property
    def _type(self) -> str:
        """Return the type key."""
        return "regex_parser"

    def parse(self, text: str) -> dict[str, str]:
        """Parse the output of an LLM call."""
        match = re.search(self.regex, text)
        if match:
            return {key: match.group(i + 1) for i, key in enumerate(self.output_keys)}
        if self.default_output_key is None:
            msg = f"Could not parse output: {text}"
            raise ValueError(msg)
        return {
            key: text if key == self.default_output_key else ""
            for key in self.output_keys
        }

```

## Overview

This is a Python source file: `regex.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Parse the output of an LLM call using a regex.

## Detailed Analysis

### Classes

#### `RegexParser`
- Inherits from: `BaseOutputParser[dict[str, str]]`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_regex.py` or `libs_langchain_langchain_classic_output_parsers_regex_test.py`
