# Documentation: prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/prompt.py`
- **Type**: .py
- **Size**: 846 bytes
- **Lines**: 12

## Original Source

```py
PREFIX = """You are an agent designed to answer questions about sets of documents.
You have access to tools for interacting with the documents, and the inputs to the tools are questions.
Sometimes, you will be asked to provide sources for your questions, in which case you should use the appropriate tool to do so.
If the question does not seem relevant to any of the tools provided, just return "I don't know" as the answer.
"""  # noqa: E501

ROUTER_PREFIX = """You are an agent designed to answer questions.
You have access to tools for interacting with different sources, and the inputs to the tools are questions.
Your main task is to decide which of the tools is relevant for answering question at hand.
For complex questions, you can break the question down into sub questions and use tools to answers the sub questions.
"""  # noqa: E501

```

## Overview

This is a Python source file: `prompt.py`


### Module Documentation

You are an agent designed to answer questions about sets of documents.
You have access to tools for interacting with the documents, and the inputs to the tools are questions.
Sometimes, you will be asked to provide sources for your questions, in which case you should use the appropriate tool to do so.
If the question does not seem relevant to any of the tools provided, just return "I don't know" as the answer.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_prompt.py` or `libs_langchain_langchain_classic_agents_agent_toolkits_vectorstore_prompt_test.py`
