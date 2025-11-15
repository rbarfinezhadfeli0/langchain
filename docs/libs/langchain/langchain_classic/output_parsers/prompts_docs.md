# Documentation: prompts.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/output_parsers/prompts.py`
- **Type**: .py
- **Size**: 507 bytes
- **Lines**: 22

## Original Source

```py
from langchain_core.prompts.prompt import PromptTemplate

NAIVE_FIX = """Instructions:
--------------
{instructions}
--------------
Completion:
--------------
{completion}
--------------

Above, the Completion did not satisfy the constraints given in the Instructions.
Error:
--------------
{error}
--------------

Please try again. Please only respond with an answer that satisfies the constraints laid out in the Instructions:"""  # noqa: E501


NAIVE_FIX_PROMPT = PromptTemplate.from_template(NAIVE_FIX)

```

## Overview

This is a Python source file: `prompts.py`

- Imports external modules

### Module Documentation

Instructions:
--------------
{instructions}
--------------
Completion:
--------------
{completion}
--------------

Above, the Completion did not satisfy the constraints given in the Instructions.
Error:
--------------
{error}
--------------

Please try again. Please only respond with an answer that satisfies the constraints laid out in the Instructions:

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_prompts.py` or `libs_langchain_langchain_classic_output_parsers_prompts_test.py`
