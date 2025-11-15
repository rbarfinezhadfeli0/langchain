# File Documentation: libs/langchain_v1/tests/unit_tests/agents/any_str.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/any_str.py`
- **Filename**: `any_str.py`
- **Extension**: `.py`
- **Size**: 487 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/unit_tests/agents/any_str.py`.

## Original Source

```py
import re
from typing import Union


class AnyStr(str):
    def __init__(self, prefix: Union[str, re.Pattern] = "") -> None:
        super().__init__()
        self.prefix = prefix

    def __eq__(self, other: object) -> bool:
        return isinstance(other, str) and (
            other.startswith(self.prefix)
            if isinstance(self.prefix, str)
            else self.prefix.match(other)
        )

    def __hash__(self) -> int:
        return hash((str(self), self.prefix))

```

## High-Level Overview

**File**: `libs/langchain_v1/tests/unit_tests/agents/any_str.py`

This file contains 19 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `re`
- `typing import Union`

#### Classes

This file defines the following classes:

- `AnyStr`

## Related Files

- **Source**: [libs/langchain_v1/tests/unit_tests/agents/any_str.py](../../../../../libs/langchain_v1/tests/unit_tests/agents/any_str.py)
- **Keyword Index**: [any_str.py_kw.md](./any_str.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

