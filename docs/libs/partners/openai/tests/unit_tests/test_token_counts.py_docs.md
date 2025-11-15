# File Documentation: libs/partners/openai/tests/unit_tests/test_token_counts.py

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/test_token_counts.py`
- **Filename**: `test_token_counts.py`
- **Extension**: `.py`
- **Size**: 987 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/openai/tests/unit_tests/test_token_counts.py`.

## Original Source

```py
import pytest

from langchain_openai import ChatOpenAI, OpenAI

_EXPECTED_NUM_TOKENS = {
    "ada": 17,
    "babbage": 17,
    "curie": 17,
    "davinci": 17,
    "gpt-4": 12,
    "gpt-4-32k": 12,
    "gpt-3.5-turbo": 12,
    "o1": 11,
    "o3": 11,
    "gpt-4o": 11,
}

_MODELS = models = ["ada", "babbage", "curie", "davinci"]
_CHAT_MODELS = ["gpt-4", "gpt-4-32k", "gpt-3.5-turbo", "o1", "o3", "gpt-4o"]


@pytest.mark.xfail(reason="Old models require different tiktoken cached file")
@pytest.mark.parametrize("model", _MODELS)
def test_openai_get_num_tokens(model: str) -> None:
    """Test get_tokens."""
    llm = OpenAI(model=model)
    assert llm.get_num_tokens("表情符号是\n🦜🔗") == _EXPECTED_NUM_TOKENS[model]


@pytest.mark.parametrize("model", _CHAT_MODELS)
def test_chat_openai_get_num_tokens(model: str) -> None:
    """Test get_tokens."""
    llm = ChatOpenAI(model=model)
    assert llm.get_num_tokens("表情符号是\n🦜🔗") == _EXPECTED_NUM_TOKENS[model]

```

## High-Level Overview

**File**: `libs/partners/openai/tests/unit_tests/test_token_counts.py`

This file contains 35 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_openai import ChatOpenAI, OpenAI`

#### Functions

This file defines the following functions:

- `test_openai_get_num_tokens(model: str)`
- `test_chat_openai_get_num_tokens(model: str)`

## Related Files

- **Source**: [libs/partners/openai/tests/unit_tests/test_token_counts.py](../../../../../libs/partners/openai/tests/unit_tests/test_token_counts.py)
- **Keyword Index**: [test_token_counts.py_kw.md](./test_token_counts.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

