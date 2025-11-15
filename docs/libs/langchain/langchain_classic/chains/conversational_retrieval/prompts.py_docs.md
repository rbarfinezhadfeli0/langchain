# File Documentation: libs/langchain/langchain_classic/chains/conversational_retrieval/prompts.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/conversational_retrieval/prompts.py`
- **Filename**: `prompts.py`
- **Extension**: `.py`
- **Size**: 733 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/conversational_retrieval/prompts.py`.

## Original Source

```py
from langchain_core.prompts.prompt import PromptTemplate

_template = """Given the following conversation and a follow up question, rephrase the follow up question to be a standalone question, in its original language.

Chat History:
{chat_history}
Follow Up Input: {question}
Standalone question:"""  # noqa: E501
CONDENSE_QUESTION_PROMPT = PromptTemplate.from_template(_template)

prompt_template = """Use the following pieces of context to answer the question at the end. If you don't know the answer, just say that you don't know, don't try to make up an answer.

{context}

Question: {question}
Helpful Answer:"""  # noqa: E501
QA_PROMPT = PromptTemplate(
    template=prompt_template, input_variables=["context", "question"]
)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/conversational_retrieval/prompts.py`

This file contains 20 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompts.prompt import PromptTemplate`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/conversational_retrieval/prompts.py](../../../../../libs/langchain/langchain_classic/chains/conversational_retrieval/prompts.py)
- **Keyword Index**: [prompts.py_kw.md](./prompts.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

