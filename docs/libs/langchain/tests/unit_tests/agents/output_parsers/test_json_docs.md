# Documentation: test_json.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/agents/output_parsers/test_json.py`
- **Type**: .py
- **Size**: 737 bytes
- **Lines**: 30

## Original Source

```py
from langchain_core.agents import AgentAction, AgentFinish

from langchain_classic.agents.output_parsers.json import JSONAgentOutputParser


def test_tool_usage() -> None:
    parser = JSONAgentOutputParser()
    _input = """    ```
{
  "action": "search",
  "action_input": "2+2"
}
```"""
    output = parser.invoke(_input)
    expected_output = AgentAction(tool="search", tool_input="2+2", log=_input)
    assert output == expected_output


def test_finish() -> None:
    parser = JSONAgentOutputParser()
    _input = """```
{
  "action": "Final Answer",
  "action_input": "4"
}
```"""
    output = parser.invoke(_input)
    expected_output = AgentFinish(return_values={"output": "4"}, log=_input)
    assert output == expected_output

```

## Overview

This is a Python source file: `test_json.py`

- Contains function definitions
- Imports external modules

### Module Documentation

```
{
  "action": "search",
  "action_input": "2+2"
}
```

## Detailed Analysis

### Functions

#### `test_tool_usage()`
- Returns: `None`

#### `test_finish()`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
