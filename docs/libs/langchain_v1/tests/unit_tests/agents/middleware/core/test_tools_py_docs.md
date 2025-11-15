# Documentation: libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py

## File Metadata
- **Path**: `libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py`
- **Type**: .py
- **Size**: 10526 bytes (10.28 KB)
- **Lines**: 337
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Test Middleware handling of tools in agents."""

from collections.abc import Callable

import pytest

from langchain.agents.factory import create_agent
from langchain.agents.middleware.types import AgentMiddleware, AgentState, ModelRequest
from langgraph.prebuilt.tool_node import ToolNode
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.tools import tool
from tests.unit_tests.agents.model import FakeToolCallingModel


def test_model_request_tools_are_base_tools() -> None:
    """Test that ModelRequest.tools contains BaseTool objects."""
    captured_requests: list[ModelRequest] = []

    @tool
    def search_tool(query: str) -> str:
        """Search for information."""
        return f"Results for: {query}"

    @tool
    def calculator(expression: str) -> str:
        """Calculate a mathematical expression."""
        return f"Result: {expression}"

    class RequestCapturingMiddleware(AgentMiddleware):
        def wrap_model_call(
            self,
            request: ModelRequest,
            handler: Callable[[ModelRequest], AIMessage],
        ) -> AIMessage:
            captured_requests.append(request)
            return handler(request)

    agent = create_agent(
        model=FakeToolCallingModel(),
        tools=[search_tool, calculator],
        system_prompt="You are a helpful assistant.",
        middleware=[RequestCapturingMiddleware()],
    )

    agent.invoke({"messages": [HumanMessage("Hello")]})

    # Verify that at least one request was captured
    assert len(captured_requests) > 0

    # Check that tools in the request are BaseTool objects
    request = captured_requests[0]
    assert isinstance(request.tools, list)
    assert len(request.tools) == 2
    assert {t.name for t in request.tools} == {"search_tool", "calculator"}


def test_middleware_can_modify_tools() -> None:
    """Test that middleware can modify the list of tools in ModelRequest."""

    @tool
    def tool_a(input: str) -> str:
        """Tool A."""
        return "A"

    @tool
    def tool_b(input: str) -> str:
        """Tool B."""
        return "B"

    @tool
    def tool_c(input: str) -> str:
        """Tool C."""
        return "C"

    class ToolFilteringMiddleware(AgentMiddleware):
        def wrap_model_call(
            self,
            request: ModelRequest,
            handler: Callable[[ModelRequest], AIMessage],
        ) -> AIMessage:
            # Only allow tool_a and tool_b
            request.tools = [t for t in request.tools if t.name in ["tool_a", "tool_b"]]
            return handler(request)

    # Model will try to call tool_a
    model = FakeToolCallingModel(
        tool_calls=[[{"args": {"input": "test"}, "id": "1", "name": "tool_a"}], []]
    )

    agent = create_agent(
        model=model,
        tools=[tool_a, tool_b, tool_c],
        system_prompt="You are a helpful assistant.",
        middleware=[ToolFilteringMiddleware()],
    )

    result = agent.invoke({"messages": [HumanMessage("Use tool_a")]})

    # Verify that the tool was executed successfully
    messages = result["messages"]
    tool_messages = [m for m in messages if isinstance(m, ToolMessage)]
    assert len(tool_messages) == 1
    assert tool_messages[0].name == "tool_a"


def test_unknown_tool_raises_error() -> None:
    """Test that using an unknown tool in ModelRequest raises a clear error."""

    @tool
    def known_tool(input: str) -> str:
        """A known tool."""
        return "result"

    @tool
    def unknown_tool(input: str) -> str:
        """An unknown tool not passed to create_agent."""
        return "unknown"

    class BadMiddleware(AgentMiddleware):
        def wrap_model_call(
            self,
            request: ModelRequest,
            handler: Callable[[ModelRequest], AIMessage],
        ) -> AIMessage:
            # Add an unknown tool
            request.tools = request.tools + [unknown_tool]
            return handler(request)

    agent = create_agent(
        model=FakeToolCallingModel(),
        tools=[known_tool],
        system_prompt="You are a helpful assistant.",
        middleware=[BadMiddleware()],
    )

    with pytest.raises(ValueError, match="Middleware returned unknown tool names"):
        agent.invoke({"messages": [HumanMessage("Hello")]})


def test_middleware_can_add_and_remove_tools() -> None:
    """Test that middleware can dynamically add/remove tools based on state."""

    @tool
    def search(query: str) -> str:
        """Search for information."""
        return f"Search results for: {query}"

    @tool
    def admin_tool(command: str) -> str:
        """Admin-only tool."""
        return f"Admin: {command}"

    class AdminState(AgentState):
        is_admin: bool

    class ConditionalToolMiddleware(AgentMiddleware[AdminState]):
        state_schema = AdminState

        def wrap_model_call(
            self,
            request: ModelRequest,
            handler: Callable[[ModelRequest], AIMessage],
        ) -> AIMessage:
            # Remove admin_tool if not admin
            if not request.state.get("is_admin", False):
                request.tools = [t for t in request.tools if t.name != "admin_tool"]
            return handler(request)

    model = FakeToolCallingModel()

    agent = create_agent(
        model=model,
        tools=[search, admin_tool],
        system_prompt="You are a helpful assistant.",
        middleware=[ConditionalToolMiddleware()],
    )

    # Test non-admin user - should not have access to admin_tool
    # We can't directly inspect the bound model, but we can verify the agent runs
    result = agent.invoke({"messages": [HumanMessage("Hello")], "is_admin": False})
    assert "messages" in result

    # Test admin user - should have access to all tools
    result = agent.invoke({"messages": [HumanMessage("Hello")], "is_admin": True})
    assert "messages" in result


def test_empty_tools_list_is_valid() -> None:
    """Test that middleware can set tools to an empty list."""

    @tool
    def some_tool(input: str) -> str:
        """Some tool."""
        return "result"

    class NoToolsMiddleware(AgentMiddleware):
        def wrap_model_call(
            self,
            request: ModelRequest,
            handler: Callable[[ModelRequest], AIMessage],
        ) -> AIMessage:
            # Remove all tools
            request.tools = []
            return handler(request)

    model = FakeToolCallingModel()

    agent = create_agent(
        model=model,
        tools=[some_tool],
        system_prompt="You are a helpful assistant.",
        middleware=[NoToolsMiddleware()],
    )

    # Should run without error even with no tools
    result = agent.invoke({"messages": [HumanMessage("Hello")]})
    assert "messages" in result


def test_tools_preserved_across_multiple_middleware() -> None:
    """Test that tool modifications by one middleware are visible to the next."""
    modification_order: list[list[str]] = []

    @tool
    def tool_a(input: str) -> str:
        """Tool A."""
        return "A"

    @tool
    def tool_b(input: str) -> str:
        """Tool B."""
        return "B"

    @tool
    def tool_c(input: str) -> str:
        """Tool C."""
        return "C"

    class FirstMiddleware(AgentMiddleware):
        def wrap_model_call(
            self,
            request: ModelRequest,
            handler: Callable[[ModelRequest], AIMessage],
        ) -> AIMessage:
            modification_order.append([t.name for t in request.tools])
            # Remove tool_c
            request.tools = [t for t in request.tools if t.name != "tool_c"]
            return handler(request)

    class SecondMiddleware(AgentMiddleware):
        def wrap_model_call(
            self,
            request: ModelRequest,
            handler: Callable[[ModelRequest], AIMessage],
        ) -> AIMessage:
            modification_order.append([t.name for t in request.tools])
            # Should not see tool_c here
            assert all(t.name != "tool_c" for t in request.tools)
            # Remove tool_b
            request.tools = [t for t in request.tools if t.name != "tool_b"]
            return handler(request)

    agent = create_agent(
        model=FakeToolCallingModel(),
        tools=[tool_a, tool_b, tool_c],
        system_prompt="You are a helpful assistant.",
        middleware=[FirstMiddleware(), SecondMiddleware()],
    )

    agent.invoke({"messages": [HumanMessage("Hello")]})

    # Verify the modification sequence
    assert len(modification_order) == 2
    # First middleware sees all three tools
    assert set(modification_order[0]) == {"tool_a", "tool_b", "tool_c"}
    # Second middleware sees tool_c removed
    assert set(modification_order[1]) == {"tool_a", "tool_b"}


def test_middleware_with_additional_tools() -> None:
    """Test middleware that provides additional tools via tools attribute."""

    @tool
    def base_tool(input: str) -> str:
        """Base tool."""
        return "base"

    @tool
    def middleware_tool(input: str) -> str:
        """Tool provided by middleware."""
        return "middleware"

    class ToolProvidingMiddleware(AgentMiddleware):
        tools = [middleware_tool]

    # Model calls the middleware-provided tool
    model = FakeToolCallingModel(
        tool_calls=[
            [{"args": {"input": "test"}, "id": "1", "name": "middleware_tool"}],
            [],
        ]
    )

    agent = create_agent(
        model=model,
        tools=[base_tool],
        system_prompt="You are a helpful assistant.",
        middleware=[ToolProvidingMiddleware()],
    )

    result = agent.invoke({"messages": [HumanMessage("Use middleware tool")]})

    # Verify that the middleware tool was executed
    messages = result["messages"]
    tool_messages = [m for m in messages if isinstance(m, ToolMessage)]
    assert len(tool_messages) == 1
    assert tool_messages[0].name == "middleware_tool"
    assert "middleware" in tool_messages[0].content.lower()


def test_tool_node_not_accepted() -> None:
    """Test that passing a ToolNode instance to create_agent raises an error."""

    @tool
    def some_tool(input: str) -> str:
        """Some tool."""
        return "result"

    tool_node = ToolNode([some_tool])

    with pytest.raises(TypeError, match="'ToolNode' object is not iterable"):
        create_agent(
            model=FakeToolCallingModel(),
            tools=tool_node,  # type: ignore[arg-type]
            system_prompt="You are a helpful assistant.",
        )

```

---

## High-Level Overview

**Module Description:**
Test Middleware handling of tools in agents.

**Summary:**
- **Imports**: 12 modules/functions imported
- **Classes**: 9 class definitions
- **Functions**: 31 function definitions

---

## Detailed Walkthrough

### Classes

#### `RequestCapturingMiddleware` (line 29)

**Methods**: `wrap_model_call`

#### `ToolFilteringMiddleware` (line 75)

**Methods**: `wrap_model_call`

#### `BadMiddleware` (line 119)

**Methods**: `wrap_model_call`

#### `AdminState` (line 153)

#### `ConditionalToolMiddleware` (line 156)

**Methods**: `wrap_model_call`

#### `NoToolsMiddleware` (line 196)

**Methods**: `wrap_model_call`

#### `FirstMiddleware` (line 239)

**Methods**: `wrap_model_call`

#### `SecondMiddleware` (line 250)

**Methods**: `wrap_model_call`

#### `ToolProvidingMiddleware` (line 293)

### Functions

#### `test_model_request_tools_are_base_tools()` (line 15)

Test that ModelRequest.tools contains BaseTool objects.

#### `test_middleware_can_modify_tools()` (line 57)

Test that middleware can modify the list of tools in ModelRequest.

#### `test_unknown_tool_raises_error()` (line 106)

Test that using an unknown tool in ModelRequest raises a clear error.

#### `test_middleware_can_add_and_remove_tools()` (line 140)

Test that middleware can dynamically add/remove tools based on state.

#### `test_empty_tools_list_is_valid()` (line 188)

Test that middleware can set tools to an empty list.

#### `test_tools_preserved_across_multiple_middleware()` (line 220)

Test that tool modifications by one middleware are visible to the next.

#### `test_middleware_with_additional_tools()` (line 280)

Test middleware that provides additional tools via tools attribute.

#### `test_tool_node_not_accepted()` (line 321)

Test that passing a ToolNode instance to create_agent raises an error.

#### `search_tool(query)` (line 20)

Search for information.

#### `calculator(expression)` (line 25)

Calculate a mathematical expression.

#### `tool_a(input)` (line 61)

Tool A.

#### `tool_b(input)` (line 66)

Tool B.

#### `tool_c(input)` (line 71)

Tool C.

#### `known_tool(input)` (line 110)

A known tool.

#### `unknown_tool(input)` (line 115)

An unknown tool not passed to create_agent.

#### `search(query)` (line 144)

Search for information.

#### `admin_tool(command)` (line 149)

Admin-only tool.

#### `some_tool(input)` (line 192)

Some tool.

#### `tool_a(input)` (line 225)

Tool A.

#### `tool_b(input)` (line 230)

Tool B.

#### `tool_c(input)` (line 235)

Tool C.

#### `base_tool(input)` (line 284)

Base tool.

#### `middleware_tool(input)` (line 289)

Tool provided by middleware.

#### `some_tool(input)` (line 325)

Some tool.

#### `wrap_model_call(self, request, handler)` (line 30)

#### `wrap_model_call(self, request, handler)` (line 76)

#### `wrap_model_call(self, request, handler)` (line 120)

#### `wrap_model_call(self, request, handler)` (line 159)

#### `wrap_model_call(self, request, handler)` (line 197)

#### `wrap_model_call(self, request, handler)` (line 240)

#### `wrap_model_call(self, request, handler)` (line 251)

### Dependencies

**Imported modules:**
- `collections.abc.Callable`
- `langchain.agents.factory.create_agent`
- `langchain.agents.middleware.types.AgentMiddleware`
- `langchain.agents.middleware.types.AgentState`
- `langchain.agents.middleware.types.ModelRequest`
- `langchain_core.messages.AIMessage`
- `langchain_core.messages.HumanMessage`
- `langchain_core.messages.ToolMessage`
- `langchain_core.tools.tool`
- `langgraph.prebuilt.tool_node.ToolNode`
- `pytest`
- `tests.unit_tests.agents.model.FakeToolCallingModel`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_tools.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
