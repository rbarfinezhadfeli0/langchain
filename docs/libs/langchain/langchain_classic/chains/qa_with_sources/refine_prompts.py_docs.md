# File Documentation: libs/langchain/langchain_classic/chains/qa_with_sources/refine_prompts.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/qa_with_sources/refine_prompts.py`
- **Filename**: `refine_prompts.py`
- **Extension**: `.py`
- **Size**: 1,303 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/qa_with_sources/refine_prompts.py`.

## Original Source

```py
from langchain_core.prompts import PromptTemplate

DEFAULT_REFINE_PROMPT_TMPL = (
    "The original question is as follows: {question}\n"
    "We have provided an existing answer, including sources: {existing_answer}\n"
    "We have the opportunity to refine the existing answer"
    "(only if needed) with some more context below.\n"
    "------------\n"
    "{context_str}\n"
    "------------\n"
    "Given the new context, refine the original answer to better "
    "answer the question. "
    "If you do update it, please update the sources as well. "
    "If the context isn't useful, return the original answer."
)
DEFAULT_REFINE_PROMPT = PromptTemplate(
    input_variables=["question", "existing_answer", "context_str"],
    template=DEFAULT_REFINE_PROMPT_TMPL,
)


DEFAULT_TEXT_QA_PROMPT_TMPL = (
    "Context information is below. \n"
    "---------------------\n"
    "{context_str}"
    "\n---------------------\n"
    "Given the context information and not prior knowledge, "
    "answer the question: {question}\n"
)
DEFAULT_TEXT_QA_PROMPT = PromptTemplate(
    input_variables=["context_str", "question"], template=DEFAULT_TEXT_QA_PROMPT_TMPL
)

EXAMPLE_PROMPT = PromptTemplate(
    template="Content: {page_content}\nSource: {source}",
    input_variables=["page_content", "source"],
)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/qa_with_sources/refine_prompts.py`

This file contains 38 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompts import PromptTemplate`

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/qa_with_sources/refine_prompts.py](../../../../../libs/langchain/langchain_classic/chains/qa_with_sources/refine_prompts.py)
- **Keyword Index**: [refine_prompts.py_kw.md](./refine_prompts.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

