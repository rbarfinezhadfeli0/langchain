# File Documentation: libs/langchain/tests/unit_tests/agents/output_parsers/test_convo_output_parser.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/agents/output_parsers/test_convo_output_parser.py`
- **Filename**: `test_convo_output_parser.py`
- **Extension**: `.py`
- **Size**: 1,065 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/agents/output_parsers/test_convo_output_parser.py`.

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

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/agents/output_parsers/test_convo_output_parser.py`

This file contains 41 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.agents import AgentAction`
- `langchain_classic.agents.conversational.output_parser import ConvoOutputParser`

#### Functions

This file defines the following functions:

- `test_normal_output_parsing()`
- `test_multiline_output_parsing()`
- `_test_convo_output(text: str, expected_tool: str, expected_tool_input: str)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/agents/output_parsers/test_convo_output_parser.py](../../../../../../libs/langchain/tests/unit_tests/agents/output_parsers/test_convo_output_parser.py)
- **Keyword Index**: [test_convo_output_parser.py_kw.md](./test_convo_output_parser.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

