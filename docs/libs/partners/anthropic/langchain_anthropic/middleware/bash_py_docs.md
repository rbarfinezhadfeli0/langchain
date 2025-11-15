# Documentation: libs/partners/anthropic/langchain_anthropic/middleware/bash.py

## File Metadata
- **Path**: `libs/partners/anthropic/langchain_anthropic/middleware/bash.py`
- **Type**: .py
- **Size**: 3202 bytes (3.13 KB)
- **Lines**: 84
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""Anthropic-specific middleware for the Claude bash tool."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Any

from langchain.agents.middleware.shell_tool import ShellToolMiddleware
from langchain.agents.middleware.types import (
    ModelRequest,
    ModelResponse,
)

# Tool type constants for Anthropic
BASH_TOOL_TYPE = "bash_20250124"
BASH_TOOL_NAME = "bash"


class ClaudeBashToolMiddleware(ShellToolMiddleware):
    """Middleware that exposes Anthropic's native bash tool to models."""

    def __init__(
        self,
        workspace_root: str | None = None,
        *,
        startup_commands: tuple[str, ...] | list[str] | str | None = None,
        shutdown_commands: tuple[str, ...] | list[str] | str | None = None,
        execution_policy: Any | None = None,
        redaction_rules: tuple[Any, ...] | list[Any] | None = None,
        tool_description: str | None = None,
        env: dict[str, Any] | None = None,
    ) -> None:
        """Initialize middleware for Claude's native bash tool.

        Args:
            workspace_root: Base directory for the shell session.
                If omitted, a temporary directory is created.
            startup_commands: Optional commands executed after the session starts.
            shutdown_commands: Optional commands executed before session shutdown.
            execution_policy: Execution policy controlling timeouts and limits.
            redaction_rules: Optional redaction rules to sanitize output.
            tool_description: Optional override for tool description.
            env: Optional environment variables for the shell session.
        """
        super().__init__(
            workspace_root=workspace_root,
            startup_commands=startup_commands,
            shutdown_commands=shutdown_commands,
            execution_policy=execution_policy,
            redaction_rules=redaction_rules,
            tool_description=tool_description,
            tool_name=BASH_TOOL_NAME,
            shell_command=("/bin/bash",),
            env=env,
        )
        # Parent class now creates the tool with name "bash" via tool_name parameter

    def wrap_model_call(
        self,
        request: ModelRequest,
        handler: Callable[[ModelRequest], ModelResponse],
    ) -> ModelResponse:
        """Replace parent's shell tool with Claude's bash descriptor."""
        filtered = [
            t for t in request.tools if getattr(t, "name", None) != BASH_TOOL_NAME
        ]
        tools = [*filtered, {"type": BASH_TOOL_TYPE, "name": BASH_TOOL_NAME}]
        return handler(request.override(tools=tools))

    async def awrap_model_call(
        self,
        request: ModelRequest,
        handler: Callable[[ModelRequest], Awaitable[ModelResponse]],
    ) -> ModelResponse:
        """Async: replace parent's shell tool with Claude's bash descriptor."""
        filtered = [
            t for t in request.tools if getattr(t, "name", None) != BASH_TOOL_NAME
        ]
        tools = [*filtered, {"type": BASH_TOOL_TYPE, "name": BASH_TOOL_NAME}]
        return await handler(request.override(tools=tools))


__all__ = ["ClaudeBashToolMiddleware"]

```

---

## High-Level Overview

**Module Description:**
Anthropic-specific middleware for the Claude bash tool.

**Summary:**
- **Imports**: 7 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 2 function definitions

---

## Detailed Walkthrough

### Classes

#### `ClaudeBashToolMiddleware` (line 19)

Middleware that exposes Anthropic's native bash tool to models.

**Methods**: `__init__`, `wrap_model_call`

### Functions

#### `__init__(self, workspace_root)` (line 22)

Initialize middleware for Claude's native bash tool.

Args:
    workspace_root: Base directory for the shell session.
        If omitted, a temporary directory is created.
    startup_commands: Optional commands executed after the session starts.
    shutdown_commands: Optional commands executed before session shutdown.
    execution_policy: Execution policy controlling timeouts and limits.
    redaction_rules: Optional redaction rules to sanitize output.
    tool_description: Optional override 

#### `wrap_model_call(self, request, handler)` (line 58)

Replace parent's shell tool with Claude's bash descriptor.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `collections.abc.Awaitable`
- `collections.abc.Callable`
- `langchain.agents.middleware.shell_tool.ShellToolMiddleware`
- `langchain.agents.middleware.types.ModelRequest`
- `langchain.agents.middleware.types.ModelResponse`
- `typing.Any`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/partners/anthropic/langchain_anthropic/middleware/bash_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
