# File Documentation: libs/langchain/langchain_classic/chains/summarize/map_reduce_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/summarize/map_reduce_prompt.py`
- **Filename**: `map_reduce_prompt.py`
- **Extension**: `.py`
- **Size**: 223 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/summarize/map_reduce_prompt.py`.

## Original Source

```py
from langchain_core.prompts import PromptTemplate

prompt_template = """Write a concise summary of the following:


"{text}"


CONCISE SUMMARY:"""
PROMPT = PromptTemplate(template=prompt_template, input_variables=["text"])

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/summarize/map_reduce_prompt.py`

This file contains 11 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompts import PromptTemplate`

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/summarize/map_reduce_prompt.py](../../../../../libs/langchain/langchain_classic/chains/summarize/map_reduce_prompt.py)
- **Keyword Index**: [map_reduce_prompt.py_kw.md](./map_reduce_prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

