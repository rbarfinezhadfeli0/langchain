# File Documentation: libs/model-profiles/tests/unit_tests/test_model_profile.py

## File Metadata

- **Path**: `libs/model-profiles/tests/unit_tests/test_model_profile.py`
- **Filename**: `test_model_profile.py`
- **Extension**: `.py`
- **Size**: 1,291 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/model-profiles/tests/unit_tests/test_model_profile.py`.

## Original Source

```py
"""Test provider and model ID mappings."""

import pytest

from langchain_model_profiles.model_profile import get_model_profile


@pytest.mark.parametrize(
    ("provider", "model_id"),
    [
        ("openai-chat", "gpt-5"),
        ("azure-openai-chat", "gpt-5"),
        ("anthropic-chat", "claude-sonnet-4-5"),
        ("vertexai", "models/gemini-2.0-flash-001"),
        ("chat-google-generative-ai", "models/gemini-2.0-flash-001"),
        ("amazon_bedrock_chat", "anthropic.claude-sonnet-4-20250514-v1:0"),
        ("amazon_bedrock_converse_chat", "anthropic.claude-sonnet-4-20250514-v1:0"),
        # ("chat-ai21", "jamba-mini"),  # no data yet  # noqa: ERA001
        ("chat-deepseek", "deepseek-reasoner"),
        ("fireworks-chat", "accounts/fireworks/models/gpt-oss-20b"),
        ("groq-chat", "llama-3.3-70b-versatile"),
        ("huggingface-chat-wrapper", "Qwen/Qwen3-235B-A22B-Thinking-2507"),
        ("mistralai-chat", "mistral-large-latest"),
        # ("chat-ollama", "llama3.1"),  # no data yet  # noqa: ERA001
        ("perplexitychat", "sonar"),
        ("xai-chat", "grok-4"),
    ],
)
def test_id_translation(provider: str, model_id: str) -> None:
    """Test translation from LangChain to model / provider IDs."""
    assert get_model_profile(provider, model_id)

```

## High-Level Overview

**File**: `libs/model-profiles/tests/unit_tests/test_model_profile.py`

This file contains 32 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_model_profiles.model_profile import get_model_profile`

#### Functions

This file defines the following functions:

- `test_id_translation(provider: str, model_id: str)`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/model-profiles/tests/unit_tests/test_model_profile.py](../../../../libs/model-profiles/tests/unit_tests/test_model_profile.py)
- **Keyword Index**: [test_model_profile.py_kw.md](./test_model_profile.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

