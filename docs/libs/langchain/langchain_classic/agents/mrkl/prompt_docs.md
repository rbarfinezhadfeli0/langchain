# Documentation: prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/mrkl/prompt.py`
- **Type**: .py
- **Size**: 640 bytes
- **Lines**: 16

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

## Overview

This is a Python source file: `prompt.py`


### Module Documentation

Answer the following questions as best you can. You have access to the following tools:

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_prompt.py` or `libs_langchain_langchain_classic_agents_mrkl_prompt_test.py`
