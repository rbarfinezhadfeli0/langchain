# File Documentation: libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log.py`
- **Filename**: `test_log.py`
- **Extension**: `.py`
- **Size**: 1,560 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log.py`.

## Original Source

```py
from langchain_core.agents import AgentAction

from langchain_classic.agents.format_scratchpad.log import format_log_to_str


def test_single_agent_action_observation() -> None:
    intermediate_steps = [
        (AgentAction(tool="Tool1", tool_input="input1", log="Log1"), "Observation1"),
    ]
    expected_result = "Log1\nObservation: Observation1\nThought: "
    assert format_log_to_str(intermediate_steps) == expected_result


def test_multiple_agent_actions_observations() -> None:
    intermediate_steps = [
        (AgentAction(tool="Tool1", tool_input="input1", log="Log1"), "Observation1"),
        (AgentAction(tool="Tool2", tool_input="input2", log="Log2"), "Observation2"),
        (AgentAction(tool="Tool3", tool_input="input3", log="Log3"), "Observation3"),
    ]
    expected_result = """Log1\nObservation: Observation1\nThought: \
Log2\nObservation: Observation2\nThought: Log3\nObservation: \
Observation3\nThought: """
    assert format_log_to_str(intermediate_steps) == expected_result


def test_custom_prefixes() -> None:
    intermediate_steps = [
        (AgentAction(tool="Tool1", tool_input="input1", log="Log1"), "Observation1"),
    ]
    observation_prefix = "Custom Observation: "
    llm_prefix = "Custom Thought: "
    expected_result = "Log1\nCustom Observation: Observation1\nCustom Thought: "
    assert (
        format_log_to_str(intermediate_steps, observation_prefix, llm_prefix)
        == expected_result
    )


def test_empty_intermediate_steps() -> None:
    output = format_log_to_str([])
    assert output == ""

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log.py`

This file contains 42 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.agents import AgentAction`
- `langchain_classic.agents.format_scratchpad.log import format_log_to_str`

#### Functions

This file defines the following functions:

- `test_single_agent_action_observation()`
- `test_multiple_agent_actions_observations()`
- `test_custom_prefixes()`
- `test_empty_intermediate_steps()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log.py](../../../../../../libs/langchain/tests/unit_tests/agents/format_scratchpad/test_log.py)
- **Keyword Index**: [test_log.py_kw.md](./test_log.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

