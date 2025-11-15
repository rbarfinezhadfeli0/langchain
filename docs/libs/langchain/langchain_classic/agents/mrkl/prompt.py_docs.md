# File Documentation: libs/langchain/langchain_classic/agents/mrkl/prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/mrkl/prompt.py`
- **Filename**: `prompt.py`
- **Extension**: `.py`
- **Size**: 640 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/mrkl/prompt.py`.

## Original Source

```py
PREFIX = """Answer the following questions as best you can. You have access to the following tools:"""  # noqa: E501
FORMAT_INSTRUCTIONS = """Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question"""
SUFFIX = """Begin!

Question: {input}
Thought:{agent_scratchpad}"""

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/mrkl/prompt.py`

This file contains 16 lines of code/content.

### Python File Analysis

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/mrkl/prompt.py](../../../../../libs/langchain/langchain_classic/agents/mrkl/prompt.py)
- **Keyword Index**: [prompt.py_kw.md](./prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

