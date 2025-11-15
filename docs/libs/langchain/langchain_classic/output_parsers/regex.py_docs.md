# File Documentation: libs/langchain/langchain_classic/output_parsers/regex.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/output_parsers/regex.py`
- **Filename**: `regex.py`
- **Extension**: `.py`
- **Size**: 1,190 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/output_parsers/regex.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/output_parsers/regex.py`

This file contains 41 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `re`
- `langchain_core.output_parsers import BaseOutputParser`
- `typing_extensions import override`

#### Classes

This file defines the following classes:

- `RegexParser`

#### Documentation

This file contains 6 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/output_parsers/regex.py](../../../../libs/langchain/langchain_classic/output_parsers/regex.py)
- **Keyword Index**: [regex.py_kw.md](./regex.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

