# File Documentation: libs/partners/huggingface/tests/integration_tests/test_chat_models.py

## File Metadata

- **Path**: `libs/partners/huggingface/tests/integration_tests/test_chat_models.py`
- **Filename**: `test_chat_models.py`
- **Extension**: `.py`
- **Size**: 751 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/huggingface/tests/integration_tests/test_chat_models.py`.

## Original Source

```py
from langchain_core.messages import AIMessageChunk

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint


def test_stream_usage() -> None:
    """Test we are able to configure stream options on models that require it."""
    llm = HuggingFaceEndpoint(  # type: ignore[call-arg]  # (model is inferred in class)
        repo_id="google/gemma-3-27b-it",
        task="conversational",
        provider="nebius",
    )

    model = ChatHuggingFace(llm=llm, stream_usage=True)

    full: AIMessageChunk | None = None
    for chunk in model.stream("hello"):
        assert isinstance(chunk, AIMessageChunk)
        full = chunk if full is None else full + chunk

    assert isinstance(full, AIMessageChunk)
    assert full.usage_metadata

```

## High-Level Overview

**File**: `libs/partners/huggingface/tests/integration_tests/test_chat_models.py`

This file contains 23 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.messages import AIMessageChunk`
- `langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint`

#### Functions

This file defines the following functions:

- `test_stream_usage()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/huggingface/tests/integration_tests/test_chat_models.py](../../../../../libs/partners/huggingface/tests/integration_tests/test_chat_models.py)
- **Keyword Index**: [test_chat_models.py_kw.md](./test_chat_models.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

