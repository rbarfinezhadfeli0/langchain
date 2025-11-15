# File Documentation: libs/partners/prompty/tests/unit_tests/test_templating.py

## File Metadata

- **Path**: `libs/partners/prompty/tests/unit_tests/test_templating.py`
- **Filename**: `test_templating.py`
- **Extension**: `.py`
- **Size**: 665 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/prompty/tests/unit_tests/test_templating.py`.

## Original Source

```py
from pathlib import Path

import pytest

from langchain_prompty import create_chat_prompt

PROMPT_DIR = Path(__file__).parent / "prompts"


def test_double_templating() -> None:
    """
    Assess whether double templating occurs when invoking a chat prompt.
    If it does, an error is thrown and the test fails.
    """

    prompt_path = PROMPT_DIR / "double_templating.prompty"
    templated_prompt = create_chat_prompt(str(prompt_path))
    query = "What do you think of this JSON object: {'key': 7}?"

    try:
        templated_prompt.invoke(input={"user_input": query})
    except KeyError as e:
        pytest.fail("Double templating occurred: " + str(e))

```

## High-Level Overview

**File**: `libs/partners/prompty/tests/unit_tests/test_templating.py`

This file contains 24 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pathlib import Path`
- `pytest`
- `langchain_prompty import create_chat_prompt`

#### Functions

This file defines the following functions:

- `test_double_templating()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/prompty/tests/unit_tests/test_templating.py](../../../../../libs/partners/prompty/tests/unit_tests/test_templating.py)
- **Keyword Index**: [test_templating.py_kw.md](./test_templating.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

