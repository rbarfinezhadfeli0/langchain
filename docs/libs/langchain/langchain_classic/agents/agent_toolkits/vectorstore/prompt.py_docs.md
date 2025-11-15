# File Documentation: libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/prompt.py`
- **Filename**: `prompt.py`
- **Extension**: `.py`
- **Size**: 846 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/prompt.py`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/prompt.py`

This file contains 12 lines of code/content.

### Python File Analysis

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/prompt.py](../../../../../../libs/langchain/langchain_classic/agents/agent_toolkits/vectorstore/prompt.py)
- **Keyword Index**: [prompt.py_kw.md](./prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

