# File Documentation: libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_prompt.py`
- **Filename**: `chain_extract_prompt.py`
- **Extension**: `.py`
- **Size**: 364 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_prompt.py`.

## Original Source

```py
prompt_template = """Given the following question and context, extract any part of the context *AS IS* that is relevant to answer the question. If none of the context is relevant return {no_output_str}.

Remember, *DO NOT* edit the extracted parts of the context.

> Question: {{question}}
> Context:
>>>
{{context}}
>>>
Extracted relevant parts:"""  # noqa: E501

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_prompt.py`

This file contains 11 lines of code/content.

### Python File Analysis

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_prompt.py](../../../../../libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_prompt.py)
- **Keyword Index**: [chain_extract_prompt.py_kw.md](./chain_extract_prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

