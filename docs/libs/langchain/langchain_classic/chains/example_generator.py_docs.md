# File Documentation: libs/langchain/langchain_classic/chains/example_generator.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/example_generator.py`
- **Filename**: `example_generator.py`
- **Extension**: `.py`
- **Size**: 741 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/example_generator.py`.

## Original Source

```py
from langchain_core.language_models import BaseLanguageModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts.few_shot import FewShotPromptTemplate
from langchain_core.prompts.prompt import PromptTemplate

TEST_GEN_TEMPLATE_SUFFIX = "Add another example."


def generate_example(
    examples: list[dict],
    llm: BaseLanguageModel,
    prompt_template: PromptTemplate,
) -> str:
    """Return another example given a list of examples for a prompt."""
    prompt = FewShotPromptTemplate(
        examples=examples,
        suffix=TEST_GEN_TEMPLATE_SUFFIX,
        input_variables=[],
        example_prompt=prompt_template,
    )
    chain = prompt | llm | StrOutputParser()
    return chain.invoke({})

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/example_generator.py`

This file contains 23 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.language_models import BaseLanguageModel`
- `langchain_core.output_parsers import StrOutputParser`
- `langchain_core.prompts.few_shot import FewShotPromptTemplate`
- `langchain_core.prompts.prompt import PromptTemplate`

#### Functions

This file defines the following functions:

- `generate_example(
    examples: list[dict],
    llm: BaseLanguageModel,
    prompt_template: PromptTemplate,
)`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/example_generator.py](../../../../libs/langchain/langchain_classic/chains/example_generator.py)
- **Keyword Index**: [example_generator.py_kw.md](./example_generator.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

