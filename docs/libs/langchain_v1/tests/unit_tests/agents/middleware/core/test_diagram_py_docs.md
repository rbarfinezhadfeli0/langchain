# Documentation: libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_diagram.py

## File Metadata
- **Path**: `libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_diagram.py`
- **Type**: .py
- **Size**: 5232 bytes (5.11 KB)
- **Lines**: 194
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from collections.abc import Callable

from syrupy.assertion import SnapshotAssertion

from langchain.agents.factory import create_agent
from langchain.agents.middleware.types import AgentMiddleware, ModelRequest
from langchain_core.messages import AIMessage

from ...model import FakeToolCallingModel


def test_create_agent_diagram(
    snapshot: SnapshotAssertion,
):
    class NoopOne(AgentMiddleware):
        def before_model(self, state, runtime):
            pass

    class NoopTwo(AgentMiddleware):
        def before_model(self, state, runtime):
            pass

    class NoopThree(AgentMiddleware):
        def before_model(self, state, runtime):
            pass

    class NoopFour(AgentMiddleware):
        def after_model(self, state, runtime):
            pass

    class NoopFive(AgentMiddleware):
        def after_model(self, state, runtime):
            pass

    class NoopSix(AgentMiddleware):
        def after_model(self, state, runtime):
            pass

    class NoopSeven(AgentMiddleware):
        def before_model(self, state, runtime):
            pass

        def after_model(self, state, runtime):
            pass

    class NoopEight(AgentMiddleware):
        def before_model(self, state, runtime):
            pass

        def after_model(self, state, runtime):
            pass

    class NoopNine(AgentMiddleware):
        def before_model(self, state, runtime):
            pass

        def after_model(self, state, runtime):
            pass

    class NoopTen(AgentMiddleware):
        def before_model(self, state, runtime):
            pass

        def wrap_model_call(
            self,
            request: ModelRequest,
            handler: Callable[[ModelRequest], AIMessage],
        ) -> AIMessage:
            return handler(request)

        def after_model(self, state, runtime):
            pass

    class NoopEleven(AgentMiddleware):
        def before_model(self, state, runtime):
            pass

        def wrap_model_call(
            self,
            request: ModelRequest,
            handler: Callable[[ModelRequest], AIMessage],
        ) -> AIMessage:
            return handler(request)

        def after_model(self, state, runtime):
            pass

    agent_zero = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
    )

    assert agent_zero.get_graph().draw_mermaid() == snapshot

    agent_one = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
        middleware=[NoopOne()],
    )

    assert agent_one.get_graph().draw_mermaid() == snapshot

    agent_two = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
        middleware=[NoopOne(), NoopTwo()],
    )

    assert agent_two.get_graph().draw_mermaid() == snapshot

    agent_three = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
        middleware=[NoopOne(), NoopTwo(), NoopThree()],
    )

    assert agent_three.get_graph().draw_mermaid() == snapshot

    agent_four = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
        middleware=[NoopFour()],
    )

    assert agent_four.get_graph().draw_mermaid() == snapshot

    agent_five = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
        middleware=[NoopFour(), NoopFive()],
    )

    assert agent_five.get_graph().draw_mermaid() == snapshot

    agent_six = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
        middleware=[NoopFour(), NoopFive(), NoopSix()],
    )

    assert agent_six.get_graph().draw_mermaid() == snapshot

    agent_seven = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
        middleware=[NoopSeven()],
    )

    assert agent_seven.get_graph().draw_mermaid() == snapshot

    agent_eight = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
        middleware=[NoopSeven(), NoopEight()],
    )

    assert agent_eight.get_graph().draw_mermaid() == snapshot

    agent_nine = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
        middleware=[NoopSeven(), NoopEight(), NoopNine()],
    )

    assert agent_nine.get_graph().draw_mermaid() == snapshot

    agent_ten = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
        middleware=[NoopTen()],
    )

    assert agent_ten.get_graph().draw_mermaid() == snapshot

    agent_eleven = create_agent(
        model=FakeToolCallingModel(),
        tools=[],
        system_prompt="You are a helpful assistant.",
        middleware=[NoopTen(), NoopEleven()],
    )

    assert agent_eleven.get_graph().draw_mermaid() == snapshot

```

---

## High-Level Overview

**Summary:**
- **Imports**: 7 modules/functions imported
- **Classes**: 11 class definitions
- **Functions**: 19 function definitions

---

## Detailed Walkthrough

### Classes

#### `NoopOne` (line 15)

**Methods**: `before_model`

#### `NoopTwo` (line 19)

**Methods**: `before_model`

#### `NoopThree` (line 23)

**Methods**: `before_model`

#### `NoopFour` (line 27)

**Methods**: `after_model`

#### `NoopFive` (line 31)

**Methods**: `after_model`

#### `NoopSix` (line 35)

**Methods**: `after_model`

#### `NoopSeven` (line 39)

**Methods**: `before_model`, `after_model`

#### `NoopEight` (line 46)

**Methods**: `before_model`, `after_model`

#### `NoopNine` (line 53)

**Methods**: `before_model`, `after_model`

#### `NoopTen` (line 60)

**Methods**: `before_model`, `wrap_model_call`, `after_model`

#### `NoopEleven` (line 74)

**Methods**: `before_model`, `wrap_model_call`, `after_model`

### Functions

#### `test_create_agent_diagram(snapshot)` (line 12)

#### `before_model(self, state, runtime)` (line 16)

#### `before_model(self, state, runtime)` (line 20)

#### `before_model(self, state, runtime)` (line 24)

#### `after_model(self, state, runtime)` (line 28)

#### `after_model(self, state, runtime)` (line 32)

#### `after_model(self, state, runtime)` (line 36)

#### `before_model(self, state, runtime)` (line 40)

#### `after_model(self, state, runtime)` (line 43)

#### `before_model(self, state, runtime)` (line 47)

#### `after_model(self, state, runtime)` (line 50)

#### `before_model(self, state, runtime)` (line 54)

#### `after_model(self, state, runtime)` (line 57)

#### `before_model(self, state, runtime)` (line 61)

#### `wrap_model_call(self, request, handler)` (line 64)

#### `after_model(self, state, runtime)` (line 71)

#### `before_model(self, state, runtime)` (line 75)

#### `wrap_model_call(self, request, handler)` (line 78)

#### `after_model(self, state, runtime)` (line 85)

### Dependencies

**Imported modules:**
- `collections.abc.Callable`
- `langchain.agents.factory.create_agent`
- `langchain.agents.middleware.types.AgentMiddleware`
- `langchain.agents.middleware.types.ModelRequest`
- `langchain_core.messages.AIMessage`
- `model.FakeToolCallingModel`
- `syrupy.assertion.SnapshotAssertion`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain_v1/tests/unit_tests/agents/middleware/core/test_diagram.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
