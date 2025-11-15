# File Documentation: libs/model-profiles/tests/unit_tests/test_chat_model.py

## File Metadata

- **Path**: `libs/model-profiles/tests/unit_tests/test_chat_model.py`
- **Filename**: `test_chat_model.py`
- **Extension**: `.py`
- **Size**: 632 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/model-profiles/tests/unit_tests/test_chat_model.py`.

## Original Source

```py
"""End to end test for fetching model profiles from a chat model."""

from langchain.chat_models import init_chat_model


def test_chat_model() -> None:
    """Test that chat model gets profile data correctly."""
    model = init_chat_model("openai:gpt-5", api_key="foo")
    assert model.profile
    assert model.profile["max_input_tokens"] == 400000
    assert model.profile["structured_output"]
    assert model.profile["pdf_inputs"]


def test_chat_model_no_data() -> None:
    """Test that chat model handles missing profile data."""
    model = init_chat_model("openai:gpt-fake", api_key="foo")
    assert model.profile == {}

```

## High-Level Overview

**File**: `libs/model-profiles/tests/unit_tests/test_chat_model.py`

This file contains 19 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain.chat_models import init_chat_model`

#### Functions

This file defines the following functions:

- `test_chat_model()`
- `test_chat_model_no_data()`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/model-profiles/tests/unit_tests/test_chat_model.py](../../../../libs/model-profiles/tests/unit_tests/test_chat_model.py)
- **Keyword Index**: [test_chat_model.py_kw.md](./test_chat_model.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

