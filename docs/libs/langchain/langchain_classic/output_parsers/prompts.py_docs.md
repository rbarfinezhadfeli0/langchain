# File Documentation: libs/langchain/langchain_classic/output_parsers/prompts.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/output_parsers/prompts.py`
- **Filename**: `prompts.py`
- **Extension**: `.py`
- **Size**: 507 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/output_parsers/prompts.py`.

## Original Source

```py
from langchain_core.prompts.prompt import PromptTemplate

NAIVE_FIX = """Instructions:
--------------
{instructions}
--------------
Completion:
--------------
{completion}
--------------

Above, the Completion did not satisfy the constraints given in the Instructions.
Error:
--------------
{error}
--------------

Please try again. Please only respond with an answer that satisfies the constraints laid out in the Instructions:"""  # noqa: E501


NAIVE_FIX_PROMPT = PromptTemplate.from_template(NAIVE_FIX)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/output_parsers/prompts.py`

This file contains 22 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompts.prompt import PromptTemplate`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/output_parsers/prompts.py](../../../../libs/langchain/langchain_classic/output_parsers/prompts.py)
- **Keyword Index**: [prompts.py_kw.md](./prompts.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

