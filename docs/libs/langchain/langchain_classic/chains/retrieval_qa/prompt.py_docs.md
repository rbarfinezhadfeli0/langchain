# File Documentation: libs/langchain/langchain_classic/chains/retrieval_qa/prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/retrieval_qa/prompt.py`
- **Filename**: `prompt.py`
- **Extension**: `.py`
- **Size**: 398 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/retrieval_qa/prompt.py`.

## Original Source

```py
from langchain_core.prompts import PromptTemplate

prompt_template = """Use the following pieces of context to answer the question at the end. If you don't know the answer, just say that you don't know, don't try to make up an answer.

{context}

Question: {question}
Helpful Answer:"""  # noqa: E501
PROMPT = PromptTemplate(
    template=prompt_template, input_variables=["context", "question"]
)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/retrieval_qa/prompt.py`

This file contains 12 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompts import PromptTemplate`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/retrieval_qa/prompt.py](../../../../../libs/langchain/langchain_classic/chains/retrieval_qa/prompt.py)
- **Keyword Index**: [prompt.py_kw.md](./prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

