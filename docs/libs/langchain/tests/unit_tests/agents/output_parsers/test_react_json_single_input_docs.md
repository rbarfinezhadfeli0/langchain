# Documentation: test_react_json_single_input.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/agents/output_parsers/test_react_json_single_input.py`
- **Type**: .py
- **Size**: 1060 bytes
- **Lines**: 39

## Original Source

```py
from langchain_core.agents import AgentAction, AgentFinish

from langchain_classic.agents.output_parsers.react_json_single_input import (
    ReActJsonSingleInputOutputParser,
)


def test_action() -> None:
    """Test standard parsing of action/action input."""
    parser = ReActJsonSingleInputOutputParser()
    _input = """Thought: agent thought here
```
{
    "action": "search",
    "action_input": "what is the temperature in SF?"
}
```
"""
    output = parser.invoke(_input)
    expected_output = AgentAction(
        tool="search",
        tool_input="what is the temperature in SF?",
        log=_input,
    )
    assert output == expected_output


def test_finish() -> None:
    """Test standard parsing of agent finish."""
    parser = ReActJsonSingleInputOutputParser()
    _input = """Thought: agent thought here
Final Answer: The temperature is 100"""
    output = parser.invoke(_input)
    expected_output = AgentFinish(
        return_values={"output": "The temperature is 100"},
        log=_input,
    )
    assert output == expected_output

```

## Overview

This is a Python source file: `test_react_json_single_input.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test standard parsing of action/action input.

## Detailed Analysis

### Functions

#### `test_action()`
- Returns: `None`

#### `test_finish()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
