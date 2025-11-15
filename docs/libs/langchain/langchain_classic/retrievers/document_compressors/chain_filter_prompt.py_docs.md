# File Documentation: libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_prompt.py`
- **Filename**: `chain_filter_prompt.py`
- **Extension**: `.py`
- **Size**: 230 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_prompt.py`.

## Original Source

```py
prompt_template = """Given the following question and context, return YES if the context is relevant to the question and NO if it isn't.

> Question: {question}
> Context:
>>>
{context}
>>>
> Relevant (YES / NO):"""  # noqa: E501

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_prompt.py`

This file contains 9 lines of code/content.

### Python File Analysis

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_prompt.py](../../../../../libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_prompt.py)
- **Keyword Index**: [chain_filter_prompt.py_kw.md](./chain_filter_prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

