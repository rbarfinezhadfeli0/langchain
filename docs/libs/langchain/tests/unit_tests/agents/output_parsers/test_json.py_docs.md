# File Documentation: libs/langchain/tests/unit_tests/agents/output_parsers/test_json.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/agents/output_parsers/test_json.py`
- **Filename**: `test_json.py`
- **Extension**: `.py`
- **Size**: 737 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/agents/output_parsers/test_json.py`.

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

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/agents/output_parsers/test_json.py`

This file contains 30 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.agents import AgentAction, AgentFinish`
- `langchain_classic.agents.output_parsers.json import JSONAgentOutputParser`

#### Functions

This file defines the following functions:

- `test_tool_usage()`
- `test_finish()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/agents/output_parsers/test_json.py](../../../../../../libs/langchain/tests/unit_tests/agents/output_parsers/test_json.py)
- **Keyword Index**: [test_json.py_kw.md](./test_json.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

