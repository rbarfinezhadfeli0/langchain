# File Documentation: libs/langchain/tests/unit_tests/agents/output_parsers/test_react_json_single_input.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/agents/output_parsers/test_react_json_single_input.py`
- **Filename**: `test_react_json_single_input.py`
- **Extension**: `.py`
- **Size**: 1,060 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/agents/output_parsers/test_react_json_single_input.py`.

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

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/agents/output_parsers/test_react_json_single_input.py`

This file contains 39 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.agents import AgentAction, AgentFinish`
- `langchain_classic.agents.output_parsers.react_json_single_input import (`

#### Functions

This file defines the following functions:

- `test_action()`
- `test_finish()`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/agents/output_parsers/test_react_json_single_input.py](../../../../../../libs/langchain/tests/unit_tests/agents/output_parsers/test_react_json_single_input.py)
- **Keyword Index**: [test_react_json_single_input.py_kw.md](./test_react_json_single_input.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

