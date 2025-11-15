# File Documentation: libs/langchain/langchain_classic/chains/llm_math/prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/llm_math/prompt.py`
- **Filename**: `prompt.py`
- **Extension**: `.py`
- **Size**: 867 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/llm_math/prompt.py`.

## Original Source

```py
from langchain_core.prompts.prompt import PromptTemplate

_PROMPT_TEMPLATE = """Translate a math problem into a expression that can be executed using Python's numexpr library. Use the output of running this code to answer the question.

Question: ${{Question with math problem.}}
```text
${{single line mathematical expression that solves the problem}}
```
...numexpr.evaluate(text)...
```output
${{Output of running the code}}
```
Answer: ${{Answer}}

Begin.

Question: What is 37593 * 67?
```text
37593 * 67
```
...numexpr.evaluate("37593 * 67")...
```output
2518731
```
Answer: 2518731

Question: 37593^(1/5)
```text
37593**(1/5)
```
...numexpr.evaluate("37593**(1/5)")...
```output
8.222831614237718
```
Answer: 8.222831614237718

Question: {question}
"""  # noqa: E501

PROMPT = PromptTemplate(
    input_variables=["question"],
    template=_PROMPT_TEMPLATE,
)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/llm_math/prompt.py`

This file contains 44 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompts.prompt import PromptTemplate`

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/llm_math/prompt.py](../../../../../libs/langchain/langchain_classic/chains/llm_math/prompt.py)
- **Keyword Index**: [prompt.py_kw.md](./prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

