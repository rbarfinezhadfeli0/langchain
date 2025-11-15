# Documentation: chain_extract_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/retrievers/document_compressors/chain_extract_prompt.py`
- **Type**: .py
- **Size**: 364 bytes
- **Lines**: 11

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

## Overview

This is a Python source file: `chain_extract_prompt.py`


### Module Documentation

Given the following question and context, extract any part of the context *AS IS* that is relevant to answer the question. If none of the context is relevant return {no_output_str}.

Remember, *DO NOT* edit the extracted parts of the context.

> Question: {{question}}
> Context:
>>>
{{context}}
>>>
Extracted relevant parts:

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_chain_extract_prompt.py` or `libs_langchain_langchain_classic_retrievers_document_compressors_chain_extract_prompt_test.py`
