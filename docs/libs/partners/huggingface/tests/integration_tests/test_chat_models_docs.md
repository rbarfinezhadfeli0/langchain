# Documentation: test_chat_models.py

## File Metadata

- **Path**: `libs/partners/huggingface/tests/integration_tests/test_chat_models.py`
- **Type**: .py
- **Size**: 751 bytes
- **Lines**: 23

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

## Overview

This is a Python source file: `test_chat_models.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test we are able to configure stream options on models that require it.

## Detailed Analysis

### Functions

#### `test_stream_usage()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
