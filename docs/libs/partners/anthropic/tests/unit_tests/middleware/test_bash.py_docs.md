# File Documentation: libs/partners/anthropic/tests/unit_tests/middleware/test_bash.py

## File Metadata

- **Path**: `libs/partners/anthropic/tests/unit_tests/middleware/test_bash.py`
- **Filename**: `test_bash.py`
- **Extension**: `.py`
- **Size**: 1,830 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/anthropic/tests/unit_tests/middleware/test_bash.py`.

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

## High-Level Overview

**File**: `libs/partners/anthropic/tests/unit_tests/middleware/test_bash.py`

This file contains 62 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `unittest.mock import MagicMock`
- `pytest`
- `langchain_anthropic.middleware.bash import ClaudeBashToolMiddleware`

#### Functions

This file defines the following functions:

- `test_creates_bash_tool(monkeypatch: pytest.MonkeyPatch)`
- `test_replaces_tool_with_claude_descriptor()`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/partners/anthropic/tests/unit_tests/middleware/test_bash.py](../../../../../../libs/partners/anthropic/tests/unit_tests/middleware/test_bash.py)
- **Keyword Index**: [test_bash.py_kw.md](./test_bash.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

