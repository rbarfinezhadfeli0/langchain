# File Documentation: libs/langchain/langchain_classic/chains/summarize/refine_prompts.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/summarize/refine_prompts.py`
- **Filename**: `refine_prompts.py`
- **Extension**: `.py`
- **Size**: 677 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/summarize/refine_prompts.py`.

## Original Source

```py
from langchain_core.prompts import PromptTemplate

REFINE_PROMPT_TMPL = """\
Your job is to produce a final summary.
We have provided an existing summary up to a certain point: {existing_answer}
We have the opportunity to refine the existing summary (only if needed) with some more context below.
------------
{text}
------------
Given the new context, refine the original summary.
If the context isn't useful, return the original summary.\
"""  # noqa: E501
REFINE_PROMPT = PromptTemplate.from_template(REFINE_PROMPT_TMPL)


prompt_template = """Write a concise summary of the following:


"{text}"


CONCISE SUMMARY:"""
PROMPT = PromptTemplate.from_template(prompt_template)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/summarize/refine_prompts.py`

This file contains 24 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompts import PromptTemplate`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/summarize/refine_prompts.py](../../../../../libs/langchain/langchain_classic/chains/summarize/refine_prompts.py)
- **Keyword Index**: [refine_prompts.py_kw.md](./refine_prompts.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

