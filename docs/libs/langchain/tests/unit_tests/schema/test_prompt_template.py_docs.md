# File Documentation: libs/langchain/tests/unit_tests/schema/test_prompt_template.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/schema/test_prompt_template.py`
- **Filename**: `test_prompt_template.py`
- **Extension**: `.py`
- **Size**: 198 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/schema/test_prompt_template.py`.

## Original Source

```py
from langchain_classic.schema.prompt_template import __all__

EXPECTED_ALL = ["BasePromptTemplate", "format_document"]


def test_all_imports() -> None:
    assert set(__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/schema/test_prompt_template.py`

This file contains 8 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.schema.prompt_template import __all__`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/schema/test_prompt_template.py](../../../../../libs/langchain/tests/unit_tests/schema/test_prompt_template.py)
- **Keyword Index**: [test_prompt_template.py_kw.md](./test_prompt_template.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

