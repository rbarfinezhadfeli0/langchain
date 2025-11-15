# Documentation: regex_dict.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/output_parsers/regex_dict.py`
- **Type**: .py
- **Size**: 1626 bytes
- **Lines**: 43

## Original Source

```py
from __future__ import annotations

import re

from langchain_core.output_parsers import BaseOutputParser


class RegexDictParser(BaseOutputParser[dict[str, str]]):
    """Parse the output of an LLM call into a Dictionary using a regex."""

    regex_pattern: str = r"{}:\s?([^.'\n']*)\.?"
    """The regex pattern to use to parse the output."""
    output_key_to_format: dict[str, str]
    """The keys to use for the output."""
    no_update_value: str | None = None
    """The default key to use for the output."""

    @property
    def _type(self) -> str:
        """Return the type key."""
        return "regex_dict_parser"

    def parse(self, text: str) -> dict[str, str]:
        """Parse the output of an LLM call."""
        result = {}
        for output_key, expected_format in self.output_key_to_format.items():
            specific_regex = self.regex_pattern.format(re.escape(expected_format))
            matches = re.findall(specific_regex, text)
            if not matches:
                msg = (
                    f"No match found for output key: {output_key} with expected format \
                        {expected_format} on text {text}"
                )
                raise ValueError(msg)
            if len(matches) > 1:
                msg = f"Multiple matches found for output key: {output_key} with \
                        expected format {expected_format} on text {text}"
                raise ValueError(msg)
            if self.no_update_value is not None and matches[0] == self.no_update_value:
                continue
            result[output_key] = matches[0]
        return result

```

## Overview

This is a Python source file: `regex_dict.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Parse the output of an LLM call into a Dictionary using a regex.

## Detailed Analysis

### Classes

#### `RegexDictParser`
- Inherits from: `BaseOutputParser[dict[str, str]]`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_regex_dict.py` or `libs_langchain_langchain_classic_output_parsers_regex_dict_test.py`
