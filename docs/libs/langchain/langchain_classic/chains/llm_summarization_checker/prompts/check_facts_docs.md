# Documentation: check_facts.txt

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/llm_summarization_checker/prompts/check_facts.txt`
- **Type**: .txt
- **Size**: 377 bytes
- **Lines**: 11

## Original Source

```txt
You are an expert fact checker. You have been hired by a major news organization to fact check a very important story.

Here is a bullet point list of facts:
"""
{assertions}
"""

For each fact, determine whether it is true or false about the subject. If you are unable to determine whether the fact is true or false, output "Undetermined".
If the fact is false, explain why.


```

## Overview

File type: .txt

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_check_facts.txt` or `libs_langchain_langchain_classic_chains_llm_summarization_checker_prompts_check_facts.txt_test.py`
