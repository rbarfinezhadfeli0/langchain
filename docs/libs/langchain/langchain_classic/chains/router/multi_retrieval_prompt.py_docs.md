# File Documentation: libs/langchain/langchain_classic/chains/router/multi_retrieval_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/router/multi_retrieval_prompt.py`
- **Filename**: `multi_retrieval_prompt.py`
- **Extension**: `.py`
- **Size**: 1,079 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/router/multi_retrieval_prompt.py`.

## Original Source

```py
"""Prompt for the router chain in the multi-retrieval qa chain."""

MULTI_RETRIEVAL_ROUTER_TEMPLATE = """\
Given a query to a question answering system select the system best suited \
for the input. You will be given the names of the available systems and a description \
of what questions the system is best suited for. You may also revise the original \
input if you think that revising it will ultimately lead to a better response.

<< FORMATTING >>
Return a markdown code snippet with a JSON object formatted to look like:
```json
{{{{
    "destination": string \\ name of the question answering system to use or "DEFAULT"
    "next_inputs": string \\ a potentially modified version of the original input
}}}}
```

REMEMBER: "destination" MUST be one of the candidate prompt names specified below OR \
it can be "DEFAULT" if the input is not well suited for any of the candidate prompts.
REMEMBER: "next_inputs" can just be the original input if you don't think any \
modifications are needed.

<< CANDIDATE PROMPTS >>
{destinations}

<< INPUT >>
{{input}}

<< OUTPUT >>
"""

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/router/multi_retrieval_prompt.py`

This file contains 31 lines of code/content.

### Python File Analysis

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/router/multi_retrieval_prompt.py](../../../../../libs/langchain/langchain_classic/chains/router/multi_retrieval_prompt.py)
- **Keyword Index**: [multi_retrieval_prompt.py_kw.md](./multi_retrieval_prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

