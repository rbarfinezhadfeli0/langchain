# Documentation: map_reduce_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/summarize/map_reduce_prompt.py`
- **Type**: .py
- **Size**: 223 bytes
- **Lines**: 11

## Original Source

```py
from langchain_core.prompts import PromptTemplate

prompt_template = """Write a concise summary of the following:


"{text}"


CONCISE SUMMARY:"""
PROMPT = PromptTemplate(template=prompt_template, input_variables=["text"])

```

## Overview

This is a Python source file: `map_reduce_prompt.py`

- Imports external modules

### Module Documentation

Write a concise summary of the following:


"{text}"


CONCISE SUMMARY:

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_map_reduce_prompt.py` or `libs_langchain_langchain_classic_chains_summarize_map_reduce_prompt_test.py`
