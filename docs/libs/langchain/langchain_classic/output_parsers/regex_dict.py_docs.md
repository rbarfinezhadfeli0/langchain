# File Documentation: libs/langchain/langchain_classic/output_parsers/regex_dict.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/output_parsers/regex_dict.py`
- **Filename**: `regex_dict.py`
- **Extension**: `.py`
- **Size**: 1,626 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/output_parsers/regex_dict.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/output_parsers/regex_dict.py`

This file contains 43 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `re`
- `langchain_core.output_parsers import BaseOutputParser`

#### Classes

This file defines the following classes:

- `RegexDictParser`

#### Documentation

This file contains 6 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/output_parsers/regex_dict.py](../../../../libs/langchain/langchain_classic/output_parsers/regex_dict.py)
- **Keyword Index**: [regex_dict.py_kw.md](./regex_dict.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

