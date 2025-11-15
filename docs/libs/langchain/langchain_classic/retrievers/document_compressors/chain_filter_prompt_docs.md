# Documentation: chain_filter_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/document_compressors/chain_filter_prompt.py`
- **Type**: .py
- **Size**: 230 bytes
- **Lines**: 9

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

## Overview

This is a Python source file: `chain_filter_prompt.py`


### Module Documentation

Given the following question and context, return YES if the context is relevant to the question and NO if it isn't.

> Question: {question}
> Context:
>>>
{context}
>>>
> Relevant (YES / NO):

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_chain_filter_prompt.py` or `libs_langchain_langchain_classic_retrievers_document_compressors_chain_filter_prompt_test.py`
