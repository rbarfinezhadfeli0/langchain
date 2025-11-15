# File Documentation: libs/langchain/langchain_classic/chains/llm_summarization_checker/prompts/are_all_true_prompt.txt

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/llm_summarization_checker/prompts/are_all_true_prompt.txt`
- **Filename**: `are_all_true_prompt.txt`
- **Extension**: `.txt`
- **Size**: 654 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/llm_summarization_checker/prompts/are_all_true_prompt.txt`.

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

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/llm_summarization_checker/prompts/are_all_true_prompt.txt`

This file contains 38 lines of code/content.

### Text File Analysis

This text file contains 38 lines.

This file contains approximately 103 words.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/llm_summarization_checker/prompts/are_all_true_prompt.txt](../../../../../../libs/langchain/langchain_classic/chains/llm_summarization_checker/prompts/are_all_true_prompt.txt)
- **Keyword Index**: [are_all_true_prompt.txt_kw.md](./are_all_true_prompt.txt_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

