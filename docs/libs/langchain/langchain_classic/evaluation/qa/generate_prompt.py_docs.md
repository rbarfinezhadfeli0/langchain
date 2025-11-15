# File Documentation: libs/langchain/langchain_classic/evaluation/qa/generate_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/evaluation/qa/generate_prompt.py`
- **Filename**: `generate_prompt.py`
- **Extension**: `.py`
- **Size**: 549 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/evaluation/qa/generate_prompt.py`.

## Original Source

```py
from langchain_core.prompts import PromptTemplate

template = """You are a teacher coming up with questions to ask on a quiz.
Given the following document, please generate a question and answer based on that document.

Example Format:
<Begin Document>
...
<End Document>
QUESTION: question here
ANSWER: answer here

These questions should be detailed and be based explicitly on information in the document. Begin!

<Begin Document>
{doc}
<End Document>"""  # noqa: E501
PROMPT = PromptTemplate(
    input_variables=["doc"],
    template=template,
)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/evaluation/qa/generate_prompt.py`

This file contains 22 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompts import PromptTemplate`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/evaluation/qa/generate_prompt.py](../../../../../libs/langchain/langchain_classic/evaluation/qa/generate_prompt.py)
- **Keyword Index**: [generate_prompt.py_kw.md](./generate_prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

