# Documentation: libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py

## File Metadata
- **Path**: `libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py`
- **Type**: .py
- **Size**: 9673 bytes (9.45 KB)
- **Lines**: 277
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Unit tests for _chain_model_call_handlers handler composition."""

import pytest
from langchain_core.messages import AIMessage

from langchain.agents.factory import _chain_model_call_handlers
from langchain.agents.middleware.types import ModelRequest, ModelResponse

from typing import cast
from langgraph.runtime import Runtime


def create_test_request(**kwargs):
    """Helper to create a `ModelRequest` with sensible defaults."""

    defaults = {
        "messages": [],
        "model": None,
        "system_prompt": None,
        "tool_choice": None,
        "tools": [],
        "response_format": None,
        "state": {},
        "runtime": cast(Runtime, object()),
    }
    defaults.update(kwargs)
    return ModelRequest(**defaults)


def create_mock_base_handler(content="test"):
    """Helper to create a base handler that returns `ModelResponse`."""

    def mock_base_handler(req):
        return ModelResponse(result=[AIMessage(content=content)], structured_response=None)

    return mock_base_handler


class TestChainModelCallHandlers:
    """Test the `_chain_model_call_handlers` composition function."""

    def test_empty_handlers_returns_none(self) -> None:
        """Test that empty handlers list returns None."""
        result = _chain_model_call_handlers([])
        assert result is None

    def test_single_handler_returns_unchanged(self) -> None:
        """Test that single handler is wrapped to normalize output."""

        def handler(request, base_handler):
            return base_handler(request)

        result = _chain_model_call_handlers([handler])
        # Result is wrapped to normalize, so it won't be identical
        assert result is not None
        assert callable(result)

    def test_two_handlers_basic_composition(self) -> None:
        """Test basic composition of two handlers."""
        execution_order = []

        def outer(request, handler):
            execution_order.append("outer-before")
            result = handler(request)
            execution_order.append("outer-after")
            return result

        def inner(request, handler):
            execution_order.append("inner-before")
            result = handler(request)
            execution_order.append("inner-after")
            return result

        composed = _chain_model_call_handlers([outer, inner])
        assert composed is not None

        result = composed(create_test_request(), create_mock_base_handler())

        assert execution_order == [
            "outer-before",
            "inner-before",
            "inner-after",
            "outer-after",
        ]
        # Result is now ModelResponse
        assert isinstance(result, ModelResponse)
        assert result.result[0].content == "test"

    def test_three_handlers_composition(self) -> None:
        """Test composition of three handlers."""
        execution_order = []

        def first(request, handler):
            execution_order.append("first-before")
            result = handler(request)
            execution_order.append("first-after")
            return result

        def second(request, handler):
            execution_order.append("second-before")
            result = handler(request)
            execution_order.append("second-after")
            return result

        def third(request, handler):
            execution_order.append("third-before")
            result = handler(request)
            execution_order.append("third-after")
            return result

        composed = _chain_model_call_handlers([first, second, third])
        assert composed is not None

        result = composed(create_test_request(), create_mock_base_handler())

        # First wraps second wraps third
        assert execution_order == [
            "first-before",
            "second-before",
            "third-before",
            "third-after",
            "second-after",
            "first-after",
        ]
        assert isinstance(result, ModelResponse)
        assert result.result[0].content == "test"

    def test_inner_handler_retry(self) -> None:
        """Test inner handler retrying before outer sees response."""
        inner_attempts = []

        def outer_passthrough(request, handler):
            return handler(request)

        def inner_with_retry(request, handler):
            for attempt in range(3):
                inner_attempts.append(attempt)
                try:
                    return handler(request)
                except ValueError:
                    if attempt == 2:
                        raise
            return AIMessage(content="should not reach")

        composed = _chain_model_call_handlers([outer_passthrough, inner_with_retry])
        assert composed is not None

        call_count = {"value": 0}

        def mock_base_handler(req):
            call_count["value"] += 1
            if call_count["value"] < 3:
                raise ValueError("fail")
            return ModelResponse(result=[AIMessage(content="success")], structured_response=None)

        result = composed(create_test_request(), mock_base_handler)

        assert inner_attempts == [0, 1, 2]
        assert isinstance(result, ModelResponse)
        assert result.result[0].content == "success"

    def test_error_to_success_conversion(self) -> None:
        """Test handler converting error to success response."""

        def outer_error_handler(request, handler):
            try:
                return handler(request)
            except Exception:
                # Middleware can return AIMessage - it will be normalized to ModelResponse
                return AIMessage(content="Fallback response")

        def inner_passthrough(request, handler):
            return handler(request)

        composed = _chain_model_call_handlers([outer_error_handler, inner_passthrough])
        assert composed is not None

        def mock_base_handler(req):
            raise ValueError("Model failed")

        result = composed(create_test_request(), mock_base_handler)

        # AIMessage was automatically converted to ModelResponse
        assert isinstance(result, ModelResponse)
        assert result.result[0].content == "Fallback response"
        assert result.structured_response is None

    def test_request_modification(self) -> None:
        """Test handlers modifying the request."""
        requests_seen = []

        def outer_add_context(request, handler):
            modified_request = create_test_request(
                messages=[*request.messages], system_prompt="Added by outer"
            )
            return handler(modified_request)

        def inner_track_request(request, handler):
            requests_seen.append(request.system_prompt)
            return handler(request)

        composed = _chain_model_call_handlers([outer_add_context, inner_track_request])
        assert composed is not None

        result = composed(create_test_request(), create_mock_base_handler(content="response"))

        assert requests_seen == ["Added by outer"]
        assert isinstance(result, ModelResponse)
        assert result.result[0].content == "response"

    def test_composition_preserves_state_and_runtime(self) -> None:
        """Test that state and runtime are passed through composition."""
        state_values = []
        runtime_values = []

        def outer(request, handler):
            state_values.append(("outer", request.state))
            runtime_values.append(("outer", request.runtime))
            return handler(request)

        def inner(request, handler):
            state_values.append(("inner", request.state))
            runtime_values.append(("inner", request.runtime))
            return handler(request)

        composed = _chain_model_call_handlers([outer, inner])
        assert composed is not None

        test_state = {"test": "state"}
        test_runtime = {"test": "runtime"}

        # Create request with state and runtime
        test_request = create_test_request()
        test_request.state = test_state
        test_request.runtime = test_runtime
        result = composed(test_request, create_mock_base_handler())

        # Both handlers should see same state and runtime
        assert state_values == [("outer", test_state), ("inner", test_state)]
        assert runtime_values == [("outer", test_runtime), ("inner", test_runtime)]
        assert isinstance(result, ModelResponse)
        assert result.result[0].content == "test"

    def test_multiple_yields_in_retry_loop(self) -> None:
        """Test handler that retries multiple times."""
        call_count = {"value": 0}

        def outer_counts_calls(request, handler):
            call_count["value"] += 1
            return handler(request)

        def inner_retries(request, handler):
            try:
                return handler(request)
            except ValueError:
                # Retry once on error
                return handler(request)

        composed = _chain_model_call_handlers([outer_counts_calls, inner_retries])
        assert composed is not None

        attempt = {"value": 0}

        def mock_base_handler(req):
            attempt["value"] += 1
            if attempt["value"] == 1:
                raise ValueError("fail")
            return ModelResponse(result=[AIMessage(content="ok")], structured_response=None)

        result = composed(create_test_request(), mock_base_handler)

        # Outer called once, inner retried so base handler called twice
        assert call_count["value"] == 1
        assert attempt["value"] == 2
        assert isinstance(result, ModelResponse)
        assert result.result[0].content == "ok"

```

---

## High-Level Overview

**Module Description:**
Unit tests for _chain_model_call_handlers handler composition.

**Summary:**
- **Imports**: 7 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 31 function definitions

---

## Detailed Walkthrough

### Classes

#### `TestChainModelCallHandlers` (line 39)

Test the `_chain_model_call_handlers` composition function.

**Methods**: `test_empty_handlers_returns_none`, `test_single_handler_returns_unchanged`, `test_two_handlers_basic_composition`, `test_three_handlers_composition`, `test_inner_handler_retry`, `test_error_to_success_conversion`, `test_request_modification`, `test_composition_preserves_state_and_runtime`, `test_multiple_yields_in_retry_loop`

### Functions

#### `create_test_request()` (line 13)

Helper to create a `ModelRequest` with sensible defaults.

#### `create_mock_base_handler(content)` (line 30)

Helper to create a base handler that returns `ModelResponse`.

#### `mock_base_handler(req)` (line 33)

#### `test_empty_handlers_returns_none(self)` (line 42)

Test that empty handlers list returns None.

#### `test_single_handler_returns_unchanged(self)` (line 47)

Test that single handler is wrapped to normalize output.

#### `test_two_handlers_basic_composition(self)` (line 58)

Test basic composition of two handlers.

#### `test_three_handlers_composition(self)` (line 89)

Test composition of three handlers.

#### `test_inner_handler_retry(self)` (line 128)

Test inner handler retrying before outer sees response.

#### `test_error_to_success_conversion(self)` (line 162)

Test handler converting error to success response.

#### `test_request_modification(self)` (line 188)

Test handlers modifying the request.

#### `test_composition_preserves_state_and_runtime(self)` (line 211)

Test that state and runtime are passed through composition.

#### `test_multiple_yields_in_retry_loop(self)` (line 244)

Test handler that retries multiple times.

#### `handler(request, base_handler)` (line 50)

#### `outer(request, handler)` (line 62)

#### `inner(request, handler)` (line 68)

#### `first(request, handler)` (line 93)

#### `second(request, handler)` (line 99)

#### `third(request, handler)` (line 105)

#### `outer_passthrough(request, handler)` (line 132)

#### `inner_with_retry(request, handler)` (line 135)

#### `mock_base_handler(req)` (line 150)

#### `outer_error_handler(request, handler)` (line 165)

#### `inner_passthrough(request, handler)` (line 172)

#### `mock_base_handler(req)` (line 178)

#### `outer_add_context(request, handler)` (line 192)

#### `inner_track_request(request, handler)` (line 198)

#### `outer(request, handler)` (line 216)

#### `inner(request, handler)` (line 221)

#### `outer_counts_calls(request, handler)` (line 248)

#### `inner_retries(request, handler)` (line 252)

#### `mock_base_handler(req)` (line 264)

### Dependencies

**Imported modules:**
- `langchain.agents.factory._chain_model_call_handlers`
- `langchain.agents.middleware.types.ModelRequest`
- `langchain.agents.middleware.types.ModelResponse`
- `langchain_core.messages.AIMessage`
- `langgraph.runtime.Runtime`
- `pytest`
- `typing.cast`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_composition.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
