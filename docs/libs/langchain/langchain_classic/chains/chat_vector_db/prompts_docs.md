# Documentation: prompts.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/chat_vector_db/prompts.py`
- **Type**: .py
- **Size**: 707 bytes
- **Lines**: 20

## Original Source

```py
from langchain_core.prompts.prompt import PromptTemplate

_template = """Given the following conversation and a follow up question, rephrase the follow up question to be a standalone question.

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

## Overview

This is a Python source file: `prompts.py`

- Imports external modules

### Module Documentation

Given the following conversation and a follow up question, rephrase the follow up question to be a standalone question.

Chat History:
{chat_history}
Follow Up Input: {question}
Standalone question:

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_prompts.py` or `libs_langchain_langchain_classic_chains_chat_vector_db_prompts_test.py`
