# File Documentation: libs/langchain/tests/unit_tests/prompts/test_base.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/prompts/test_base.py`
- **Filename**: `test_base.py`
- **Extension**: `.py`
- **Size**: 377 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/prompts/test_base.py`.

## Original Source

```py
from langchain_classic.prompts.base import __all__

EXPECTED_ALL = [
    "BasePromptTemplate",
    "StringPromptTemplate",
    "StringPromptValue",
    "_get_jinja2_variables_from_template",
    "check_valid_template",
    "get_template_variables",
    "jinja2_formatter",
    "validate_jinja2",
]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/prompts/test_base.py`

This file contains 17 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.prompts.base import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/prompts/test_base.py](../../../../../libs/langchain/tests/unit_tests/prompts/test_base.py)
- **Keyword Index**: [test_base.py_kw.md](./test_base.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

