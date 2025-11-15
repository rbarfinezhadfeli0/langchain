# Documentation: are_all_true_prompt.txt

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/llm_summarization_checker/prompts/are_all_true_prompt.txt`
- **Type**: .txt
- **Size**: 654 bytes
- **Lines**: 38

## Original Source

```txt
Below are some assertions that have been fact checked and are labeled as true or false.

If all of the assertions are true, return "True". If any of the assertions are false, return "False".

Here are some examples:
===

Checked Assertions: """
- The sky is red: False
- Water is made of lava: False
- The sun is a star: True
"""
Result: False

===

Checked Assertions: """
- The sky is blue: True
- Water is wet: True
- The sun is a star: True
"""
Result: True

===

Checked Assertions: """
- The sky is blue - True
- Water is made of lava- False
- The sun is a star - True
"""
Result: False

===

Checked Assertions:"""
{checked_assertions}
"""
Result:
```

## Overview

File type: .txt

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_are_all_true_prompt.txt` or `libs_langchain_langchain_classic_chains_llm_summarization_checker_prompts_are_all_true_prompt.txt_test.py`
