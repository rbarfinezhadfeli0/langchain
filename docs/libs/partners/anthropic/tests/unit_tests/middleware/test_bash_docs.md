# Documentation: test_bash.py

## File Metadata

- **Path**: `libs/partners/anthropic/tests/unit_tests/middleware/test_bash.py`
- **Type**: .py
- **Size**: 1830 bytes
- **Lines**: 62

## Original Source

```py
from __future__ import annotations

from unittest.mock import MagicMock

import pytest

pytest.importorskip(
    "anthropic", reason="Anthropic SDK is required for Claude middleware tests"
)

from langchain_anthropic.middleware.bash import ClaudeBashToolMiddleware


def test_creates_bash_tool(monkeypatch: pytest.MonkeyPatch) -> None:
    """Test that ClaudeBashToolMiddleware creates a tool named 'bash'."""
    middleware = ClaudeBashToolMiddleware()

    # Should have exactly one tool registered (from parent)
    assert len(middleware.tools) == 1

    # Tool is named "bash" (via tool_name parameter)
    bash_tool = middleware.tools[0]
    assert bash_tool.name == "bash"


def test_replaces_tool_with_claude_descriptor() -> None:
    """Test wrap_model_call replaces bash tool with Claude's bash descriptor."""
    from langchain.agents.middleware.types import ModelRequest

    middleware = ClaudeBashToolMiddleware()

    # Create a mock request with the bash tool (inherited from parent)
    bash_tool = middleware.tools[0]
    request = ModelRequest(
        model=MagicMock(),
        system_prompt=None,
        messages=[],
        tool_choice=None,
        tools=[bash_tool],
        response_format=None,
        state={"messages": []},
        runtime=MagicMock(),
    )

    # Mock handler that captures the modified request
    captured_request = None

    def handler(req: ModelRequest) -> MagicMock:
        nonlocal captured_request
        captured_request = req
        return MagicMock()

    middleware.wrap_model_call(request, handler)

    # The bash tool should be replaced with Claude's native bash descriptor
    assert captured_request is not None
    assert len(captured_request.tools) == 1
    assert captured_request.tools[0] == {
        "type": "bash_20250124",
        "name": "bash",
    }

```

## Overview

This is a Python source file: `test_bash.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test that ClaudeBashToolMiddleware creates a tool named 'bash'.

## Detailed Analysis

### Functions

#### `test_creates_bash_tool(monkeypatch: pytest.MonkeyPatch)`
- Returns: `None`

#### `test_replaces_tool_with_claude_descriptor()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
