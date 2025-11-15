# Documentation: refine_prompts.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/summarize/refine_prompts.py`
- **Type**: .py
- **Size**: 677 bytes
- **Lines**: 24

## Original Source

```py
from langchain_core.prompts import PromptTemplate

REFINE_PROMPT_TMPL = """\
Your job is to produce a final summary.
We have provided an existing summary up to a certain point: {existing_answer}
We have the opportunity to refine the existing summary (only if needed) with some more context below.
------------
{text}
------------
Given the new context, refine the original summary.
If the context isn't useful, return the original summary.\
"""  # noqa: E501
REFINE_PROMPT = PromptTemplate.from_template(REFINE_PROMPT_TMPL)


prompt_template = """Write a concise summary of the following:


"{text}"


CONCISE SUMMARY:"""
PROMPT = PromptTemplate.from_template(prompt_template)

```

## Overview

This is a Python source file: `refine_prompts.py`

- Imports external modules

### Module Documentation

\
Your job is to produce a final summary.
We have provided an existing summary up to a certain point: {existing_answer}
We have the opportunity to refine the existing summary (only if needed) with some more context below.
------------
{text}
------------
Given the new context, refine the original summary.
If the context isn't useful, return the original summary.\

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_refine_prompts.py` or `libs_langchain_langchain_classic_chains_summarize_refine_prompts_test.py`
