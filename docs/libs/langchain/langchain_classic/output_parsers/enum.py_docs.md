# File Documentation: libs/langchain/langchain_classic/output_parsers/enum.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/output_parsers/enum.py`
- **Filename**: `enum.py`
- **Extension**: `.py`
- **Size**: 1,371 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/output_parsers/enum.py`.

## Original Source

```py
from enum import Enum

from langchain_core.exceptions import OutputParserException
from langchain_core.output_parsers import BaseOutputParser
from langchain_core.utils import pre_init
from typing_extensions import override


class EnumOutputParser(BaseOutputParser[Enum]):
    """Parse an output that is one of a set of values."""

    enum: type[Enum]
    """The enum to parse. Its values must be strings."""

    @pre_init
    def _raise_deprecation(cls, values: dict) -> dict:
        enum = values["enum"]
        if not all(isinstance(e.value, str) for e in enum):
            msg = "Enum values must be strings"
            raise ValueError(msg)
        return values

    @property
    def _valid_values(self) -> list[str]:
        return [e.value for e in self.enum]

    @override
    def parse(self, response: str) -> Enum:
        try:
            return self.enum(response.strip())
        except ValueError as e:
            msg = (
                f"Response '{response}' is not one of the "
                f"expected values: {self._valid_values}"
            )
            raise OutputParserException(msg) from e

    @override
    def get_format_instructions(self) -> str:
        return f"Select one of the following options: {', '.join(self._valid_values)}"

    @property
    @override
    def OutputType(self) -> type[Enum]:
        return self.enum

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/output_parsers/enum.py`

This file contains 46 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `enum import Enum`
- `langchain_core.exceptions import OutputParserException`
- `langchain_core.output_parsers import BaseOutputParser`
- `langchain_core.utils import pre_init`
- `typing_extensions import override`

#### Classes

This file defines the following classes:

- `EnumOutputParser`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/output_parsers/enum.py](../../../../libs/langchain/langchain_classic/output_parsers/enum.py)
- **Keyword Index**: [enum.py_kw.md](./enum.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

