# File Documentation: libs/core/tests/unit_tests/prompts/test_string.py

## File Metadata

- **Path**: `libs/core/tests/unit_tests/prompts/test_string.py`
- **Filename**: `test_string.py`
- **Extension**: `.py`
- **Size**: 996 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/prompts/test_string.py`.

## Original Source

```py
import pytest
from packaging import version

from langchain_core.prompts.string import mustache_schema
from langchain_core.utils.pydantic import PYDANTIC_VERSION

PYDANTIC_VERSION_AT_LEAST_29 = version.parse("2.9") <= PYDANTIC_VERSION


@pytest.mark.skipif(
    not PYDANTIC_VERSION_AT_LEAST_29,
    reason=(
        "Only test with most recent version of pydantic. "
        "Pydantic introduced small fixes to generated JSONSchema on minor versions."
    ),
)
def test_mustache_schema_parent_child() -> None:
    template = "{{x.y}} {{x}}"
    expected = {
        "$defs": {
            "x": {
                "properties": {"y": {"default": None, "title": "Y", "type": "string"}},
                "title": "x",
                "type": "object",
            }
        },
        "properties": {"x": {"$ref": "#/$defs/x", "default": None}},
        "title": "PromptInput",
        "type": "object",
    }
    actual = mustache_schema(template).model_json_schema()
    assert expected == actual

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/prompts/test_string.py`

This file contains 33 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `packaging import version`
- `langchain_core.prompts.string import mustache_schema`
- `langchain_core.utils.pydantic import PYDANTIC_VERSION`

#### Functions

This file defines the following functions:

- `test_mustache_schema_parent_child()`

## Related Files

- **Source**: [libs/core/tests/unit_tests/prompts/test_string.py](../../../../../libs/core/tests/unit_tests/prompts/test_string.py)
- **Keyword Index**: [test_string.py_kw.md](./test_string.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

