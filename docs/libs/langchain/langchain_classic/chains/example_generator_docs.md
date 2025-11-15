# Documentation: example_generator.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/example_generator.py`
- **Type**: .py
- **Size**: 741 bytes
- **Lines**: 23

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

## Overview

This is a Python source file: `example_generator.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Return another example given a list of examples for a prompt.

## Detailed Analysis

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_example_generator.py` or `libs_langchain_langchain_classic_chains_example_generator_test.py`
