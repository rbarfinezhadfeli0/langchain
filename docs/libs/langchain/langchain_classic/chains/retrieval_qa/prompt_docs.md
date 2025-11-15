# Documentation: prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/retrieval_qa/prompt.py`
- **Type**: .py
- **Size**: 398 bytes
- **Lines**: 12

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

## Overview

This is a Python source file: `prompt.py`

- Imports external modules

### Module Documentation

Use the following pieces of context to answer the question at the end. If you don't know the answer, just say that you don't know, don't try to make up an answer.

{context}

Question: {question}
Helpful Answer:

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_prompt.py` or `libs_langchain_langchain_classic_chains_retrieval_qa_prompt_test.py`
