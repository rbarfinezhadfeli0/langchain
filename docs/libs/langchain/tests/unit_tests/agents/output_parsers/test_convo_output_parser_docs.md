# Documentation: test_convo_output_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/agents/output_parsers/test_convo_output_parser.py`
- **Type**: .py
- **Size**: 1065 bytes
- **Lines**: 41

## Original Source

```py
from langchain_core.agents import AgentAction

from langchain_classic.agents.conversational.output_parser import ConvoOutputParser


def test_normal_output_parsing() -> None:
    _test_convo_output(
        """
Action: my_action
Action Input: my action input
""",
        "my_action",
        "my action input",
    )


def test_multiline_output_parsing() -> None:
    _test_convo_output(
        """
Thought: Do I need to use a tool? Yes
Action: evaluate_code
Action Input: Evaluate Code with the following Python content:
```python
print("Hello fifty shades of gray mans!"[::-1])  # noqa: T201
```
""",
        "evaluate_code",
        """
Evaluate Code with the following Python content:
```python
print("Hello fifty shades of gray mans!"[::-1])  # noqa: T201
```""".lstrip(),
    )


def _test_convo_output(text: str, expected_tool: str, expected_tool_input: str) -> None:
    result = ConvoOutputParser().parse(text.strip())
    assert isinstance(result, AgentAction)
    assert result.tool == expected_tool
    assert result.tool_input == expected_tool_input

```

## Overview

This is a Python source file: `test_convo_output_parser.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Action: my_action
Action Input: my action input

## Detailed Analysis

### Functions

#### `test_normal_output_parsing()`
- Returns: `None`

#### `test_multiline_output_parsing()`
- Returns: `None`

#### `_test_convo_output(text: str, expected_tool: str, expected_tool_input: str)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
