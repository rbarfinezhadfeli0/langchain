# Documentation: libs/partners/openai/tests/unit_tests/chat_models/test_prompt_cache_key.py

## File Metadata
- **Path**: `libs/partners/openai/tests/unit_tests/chat_models/test_prompt_cache_key.py`
- **Type**: .py
- **Size**: 3291 bytes (3.21 KB)
- **Lines**: 88
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""Unit tests for prompt_cache_key parameter."""

from langchain_core.messages import HumanMessage

from langchain_openai import ChatOpenAI


def test_prompt_cache_key_parameter_inclusion() -> None:
    """Test that prompt_cache_key parameter is properly included in request payload."""
    chat = ChatOpenAI(model="gpt-4o-mini", max_completion_tokens=10)
    messages = [HumanMessage("Hello")]

    payload = chat._get_request_payload(messages, prompt_cache_key="test-cache-key")
    assert "prompt_cache_key" in payload
    assert payload["prompt_cache_key"] == "test-cache-key"


def test_prompt_cache_key_parameter_exclusion() -> None:
    """Test that prompt_cache_key parameter behavior matches OpenAI API."""
    chat = ChatOpenAI(model="gpt-4o-mini", max_completion_tokens=10)
    messages = [HumanMessage("Hello")]

    # Test with explicit None (OpenAI should accept None values (marked Optional))
    payload = chat._get_request_payload(messages, prompt_cache_key=None)
    assert "prompt_cache_key" in payload
    assert payload["prompt_cache_key"] is None


def test_prompt_cache_key_per_call() -> None:
    """Test that prompt_cache_key can be passed per-call with different values."""
    chat = ChatOpenAI(model="gpt-4o-mini", max_completion_tokens=10)
    messages = [HumanMessage("Hello")]

    # Test different cache keys per call
    payload1 = chat._get_request_payload(messages, prompt_cache_key="cache-v1")
    payload2 = chat._get_request_payload(messages, prompt_cache_key="cache-v2")

    assert payload1["prompt_cache_key"] == "cache-v1"
    assert payload2["prompt_cache_key"] == "cache-v2"

    # Test dynamic cache key assignment
    cache_keys = ["customer-v1", "support-v1", "feedback-v1"]

    for cache_key in cache_keys:
        payload = chat._get_request_payload(messages, prompt_cache_key=cache_key)
        assert "prompt_cache_key" in payload
        assert payload["prompt_cache_key"] == cache_key


def test_prompt_cache_key_model_kwargs() -> None:
    """Test prompt_cache_key via model_kwargs and method precedence."""
    messages = [HumanMessage("Hello world")]

    # Test model-level via model_kwargs
    chat = ChatOpenAI(
        model="gpt-4o-mini",
        max_completion_tokens=10,
        model_kwargs={"prompt_cache_key": "model-level-cache"},
    )
    payload = chat._get_request_payload(messages)
    assert "prompt_cache_key" in payload
    assert payload["prompt_cache_key"] == "model-level-cache"

    # Test that per-call cache key overrides model-level
    payload_override = chat._get_request_payload(
        messages, prompt_cache_key="per-call-cache"
    )
    assert payload_override["prompt_cache_key"] == "per-call-cache"


def test_prompt_cache_key_responses_api() -> None:
    """Test that prompt_cache_key works with Responses API."""
    chat = ChatOpenAI(
        model="gpt-4o-mini",
        use_responses_api=True,
        output_version="responses/v1",
        max_completion_tokens=10,
    )

    messages = [HumanMessage("Hello")]
    payload = chat._get_request_payload(
        messages, prompt_cache_key="responses-api-cache-v1"
    )

    # prompt_cache_key should be present regardless of API type
    assert "prompt_cache_key" in payload
    assert payload["prompt_cache_key"] == "responses-api-cache-v1"

```

---

## High-Level Overview

**Module Description:**
Unit tests for prompt_cache_key parameter.

**Summary:**
- **Imports**: 2 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 5 function definitions

---

## Detailed Walkthrough

### Functions

#### `test_prompt_cache_key_parameter_inclusion()` (line 8)

Test that prompt_cache_key parameter is properly included in request payload.

#### `test_prompt_cache_key_parameter_exclusion()` (line 18)

Test that prompt_cache_key parameter behavior matches OpenAI API.

#### `test_prompt_cache_key_per_call()` (line 29)

Test that prompt_cache_key can be passed per-call with different values.

#### `test_prompt_cache_key_model_kwargs()` (line 50)

Test prompt_cache_key via model_kwargs and method precedence.

#### `test_prompt_cache_key_responses_api()` (line 71)

Test that prompt_cache_key works with Responses API.

### Dependencies

**Imported modules:**
- `langchain_core.messages.HumanMessage`
- `langchain_openai.ChatOpenAI`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/partners/openai/tests/unit_tests/chat_models/test_prompt_cache_key.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
