# Documentation: revise_summary.txt

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/llm_summarization_checker/prompts/revise_summary.txt`
- **Type**: .txt
- **Size**: 416 bytes
- **Lines**: 17

## Original Source

```txt
Below are some assertions that have been fact checked and are labeled as true or false. If the answer is false, a suggestion is given for a correction.

Checked Assertions:
"""
{checked_assertions}
"""

Original Summary:
"""
{summary}
"""

Using these checked assertions, rewrite the original summary to be completely true.

The output should have the same structure and formatting as the original summary.

Summary:
```

## Overview

File type: .txt

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_revise_summary.txt` or `libs_langchain_langchain_classic_chains_llm_summarization_checker_prompts_revise_summary.txt_test.py`
