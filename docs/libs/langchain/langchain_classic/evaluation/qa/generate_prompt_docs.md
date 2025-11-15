# Documentation: generate_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/evaluation/qa/generate_prompt.py`
- **Type**: .py
- **Size**: 549 bytes
- **Lines**: 22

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

## Overview

This is a Python source file: `generate_prompt.py`

- Imports external modules

### Module Documentation

You are a teacher coming up with questions to ask on a quiz.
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
<End Document>

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_generate_prompt.py` or `libs_langchain_langchain_classic_evaluation_qa_generate_prompt_test.py`
