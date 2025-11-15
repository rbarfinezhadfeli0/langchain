# File Documentation: libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py`
- **Filename**: `test_return_direct_graph.py`
- **Extension**: `.py`
- **Size**: 2,488 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py`.

## Original Source

```py
"""Tests for return_direct tool graph structure."""

from langchain_core.tools import tool
from syrupy.assertion import SnapshotAssertion

from langchain.agents.factory import create_agent

from .model import FakeToolCallingModel


def test_agent_graph_without_return_direct_tools(snapshot: SnapshotAssertion) -> None:
    """Test that graph WITHOUT return_direct tools does NOT have edge from tools to end."""

    @tool
    def normal_tool(input_string: str) -> str:
        """A normal tool without return_direct."""
        return input_string

    agent = create_agent(
        model=FakeToolCallingModel(),
        tools=[normal_tool],
        system_prompt="You are a helpful assistant.",
    )

    # The mermaid diagram should NOT include an edge from tools to __end__
    # when no tools have return_direct=True
    mermaid_diagram = agent.get_graph().draw_mermaid()
    assert mermaid_diagram == snapshot


def test_agent_graph_with_return_direct_tool(snapshot: SnapshotAssertion) -> None:
    """Test that graph WITH return_direct tools has correct edge from tools to end."""

    @tool(return_direct=True)
    def return_direct_tool(input_string: str) -> str:
        """A tool with return_direct=True."""
        return input_string

    agent = create_agent(
        model=FakeToolCallingModel(),
        tools=[return_direct_tool],
        system_prompt="You are a helpful assistant.",
    )

    # The mermaid diagram SHOULD include an edge from tools to __end__
    # when at least one tool has return_direct=True
    mermaid_diagram = agent.get_graph().draw_mermaid()
    assert mermaid_diagram == snapshot


def test_agent_graph_with_mixed_tools(snapshot: SnapshotAssertion) -> None:
    """Test that graph with mixed tools (some return_direct, some not) has correct edges."""

    @tool(return_direct=True)
    def return_direct_tool(input_string: str) -> str:
        """A tool with return_direct=True."""
        return input_string

    @tool
    def normal_tool(input_string: str) -> str:
        """A normal tool without return_direct."""
        return input_string

    agent = create_agent(
        model=FakeToolCallingModel(),
        tools=[return_direct_tool, normal_tool],
        system_prompt="You are a helpful assistant.",
    )

    # The mermaid diagram SHOULD include an edge from tools to __end__
    # because at least one tool has return_direct=True
    mermaid_diagram = agent.get_graph().draw_mermaid()
    assert mermaid_diagram == snapshot

```

## High-Level Overview

**File**: `libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py`

This file contains 74 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.tools import tool`
- `syrupy.assertion import SnapshotAssertion`
- `langchain.agents.factory import create_agent`
- `.model import FakeToolCallingModel`

#### Functions

This file defines the following functions:

- `test_agent_graph_without_return_direct_tools(snapshot: SnapshotAssertion)`
- `test_agent_graph_with_return_direct_tool(snapshot: SnapshotAssertion)`
- `test_agent_graph_with_mixed_tools(snapshot: SnapshotAssertion)`

#### Documentation

This file contains 8 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py](../../../../../libs/langchain_v1/tests/unit_tests/agents/test_return_direct_graph.py)
- **Keyword Index**: [test_return_direct_graph.py_kw.md](./test_return_direct_graph.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

