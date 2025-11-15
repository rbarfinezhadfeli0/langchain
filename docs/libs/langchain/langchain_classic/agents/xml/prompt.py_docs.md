# File Documentation: libs/langchain/langchain_classic/agents/xml/prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/xml/prompt.py`
- **Filename**: `prompt.py`
- **Extension**: `.py`
- **Size**: 766 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/xml/prompt.py`.

## Original Source

```py
# TODO: deprecate
agent_instructions = """You are a helpful assistant. Help the user answer any questions.

You have access to the following tools:

{tools}

In order to use a tool, you can use <tool></tool> and <tool_input></tool_input> tags. \
You will then get back a response in the form <observation></observation>
For example, if you have a tool called 'search' that could run a google search, in order to search for the weather in SF you would respond:

<tool>search</tool><tool_input>weather in SF</tool_input>
<observation>64 degrees</observation>

When you are done, respond with a final answer between <final_answer></final_answer>. For example:

<final_answer>The weather in SF is 64 degrees</final_answer>

Begin!

Question: {question}"""  # noqa: E501

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/xml/prompt.py`

This file contains 22 lines of code/content.

### Python File Analysis

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/xml/prompt.py](../../../../../libs/langchain/langchain_classic/agents/xml/prompt.py)
- **Keyword Index**: [prompt.py_kw.md](./prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

