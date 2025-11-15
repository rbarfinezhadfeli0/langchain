# File Documentation: libs/langchain/tests/unit_tests/agents/output_parsers/test_react_single_input.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/agents/output_parsers/test_react_single_input.py`
- **Filename**: `test_react_single_input.py`
- **Extension**: `.py`
- **Size**: 1,451 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/agents/output_parsers/test_react_single_input.py`.

## Original Source

```py
import pytest
from langchain_core.agents import AgentAction, AgentFinish
from langchain_core.exceptions import OutputParserException

from langchain_classic.agents.output_parsers.react_single_input import (
    ReActSingleInputOutputParser,
)


def test_action() -> None:
    """Test standard parsing of action/action input."""
    parser = ReActSingleInputOutputParser()
    _input = """Thought: agent thought here
Action: search
Action Input: what is the temperature in SF?"""
    output = parser.invoke(_input)
    expected_output = AgentAction(
        tool="search",
        tool_input="what is the temperature in SF?",
        log=_input,
    )
    assert output == expected_output


def test_finish() -> None:
    """Test standard parsing of agent finish."""
    parser = ReActSingleInputOutputParser()
    _input = """Thought: agent thought here
Final Answer: The temperature is 100"""
    output = parser.invoke(_input)
    expected_output = AgentFinish(
        return_values={"output": "The temperature is 100"},
        log=_input,
    )
    assert output == expected_output


def test_action_with_finish() -> None:
    """Test that if final thought is in action/action input, error is raised."""
    parser = ReActSingleInputOutputParser()
    _input = """Thought: agent thought here
Action: search Final Answer:
Action Input: what is the temperature in SF?"""
    with pytest.raises(OutputParserException):
        parser.invoke(_input)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/agents/output_parsers/test_react_single_input.py`

This file contains 46 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_core.agents import AgentAction, AgentFinish`
- `langchain_core.exceptions import OutputParserException`
- `langchain_classic.agents.output_parsers.react_single_input import (`

#### Functions

This file defines the following functions:

- `test_action()`
- `test_finish()`
- `test_action_with_finish()`

#### Documentation

This file contains 6 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/agents/output_parsers/test_react_single_input.py](../../../../../../libs/langchain/tests/unit_tests/agents/output_parsers/test_react_single_input.py)
- **Keyword Index**: [test_react_single_input.py_kw.md](./test_react_single_input.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

