# File Documentation: libs/partners/anthropic/tests/unit_tests/test_llms.py

## File Metadata

- **Path**: `libs/partners/anthropic/tests/unit_tests/test_llms.py`
- **Filename**: `test_llms.py`
- **Extension**: `.py`
- **Size**: 752 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/anthropic/tests/unit_tests/test_llms.py`.

## Original Source

```py
import os

from langchain_anthropic import AnthropicLLM

os.environ["ANTHROPIC_API_KEY"] = "foo"


def test_anthropic_model_params() -> None:
    # Test standard tracing params
    llm = AnthropicLLM(model="foo")  # type: ignore[call-arg]

    ls_params = llm._get_ls_params()
    assert ls_params == {
        "ls_provider": "anthropic",
        "ls_model_type": "llm",
        "ls_model_name": "foo",
        "ls_max_tokens": 1024,
    }

    llm = AnthropicLLM(model="foo", temperature=0.1)  # type: ignore[call-arg]

    ls_params = llm._get_ls_params()
    assert ls_params == {
        "ls_provider": "anthropic",
        "ls_model_type": "llm",
        "ls_model_name": "foo",
        "ls_max_tokens": 1024,
        "ls_temperature": 0.1,
    }

```

## High-Level Overview

**File**: `libs/partners/anthropic/tests/unit_tests/test_llms.py`

This file contains 30 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `os`
- `langchain_anthropic import AnthropicLLM`

#### Functions

This file defines the following functions:

- `test_anthropic_model_params()`

## Related Files

- **Source**: [libs/partners/anthropic/tests/unit_tests/test_llms.py](../../../../../libs/partners/anthropic/tests/unit_tests/test_llms.py)
- **Keyword Index**: [test_llms.py_kw.md](./test_llms.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

