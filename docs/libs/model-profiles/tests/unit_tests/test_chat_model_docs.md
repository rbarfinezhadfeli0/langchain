# Documentation: test_chat_model.py

## File Metadata

- **Path**: `libs/model-profiles/tests/unit_tests/test_chat_model.py`
- **Type**: .py
- **Size**: 632 bytes
- **Lines**: 19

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

## Overview

This is a Python source file: `test_chat_model.py`

- Contains function definitions
- Imports external modules

### Module Documentation

End to end test for fetching model profiles from a chat model.

## Detailed Analysis

### Functions

#### `test_chat_model()`
- Returns: `None`

#### `test_chat_model_no_data()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
