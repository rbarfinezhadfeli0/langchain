# Keywords: libs/langchain/langchain_classic/output_parsers/retry.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/output_parsers/retry.py`.

---

### Classs

#### `RetryOutputParser`

- **Type**: class
- **Description**: Wrap a parser and try to fix parsing errors.

Does this by passing the original prompt and the completion to another
LLM, and telling it the completion did not satisfy criteria in the prompt.
- **Line**: 54
- **Reference**: [libs/langchain/langchain_classic/output_parsers/retry.py:54](../libs/langchain/langchain_classic/output_parsers/retry_docs.md)
- **Methods**: `from_llm`, `parse_with_prompt`, `parse`, `get_format_instructions`, `_type`, `OutputType`

#### `RetryOutputParserRetryChainInput`

- **Type**: class
- **Description**: Retry chain input for RetryOutputParser.
- **Line**: 39
- **Reference**: [libs/langchain/langchain_classic/output_parsers/retry.py:39](../libs/langchain/langchain_classic/output_parsers/retry_docs.md)
- **Methods**: 

#### `RetryWithErrorOutputParser`

- **Type**: class
- **Description**: Wrap a parser and try to fix parsing errors.

Does this by passing the original prompt, the completion, AND the error
that was raised to another language model and telling it that the completion
did n
- **Line**: 187
- **Reference**: [libs/langchain/langchain_classic/output_parsers/retry.py:187](../libs/langchain/langchain_classic/output_parsers/retry_docs.md)
- **Methods**: `from_llm`, `parse_with_prompt`, `parse`, `get_format_instructions`, `_type`, `OutputType`

#### `RetryWithErrorOutputParserRetryChainInput`

- **Type**: class
- **Description**: Retry chain input for RetryWithErrorOutputParser.
- **Line**: 46
- **Reference**: [libs/langchain/langchain_classic/output_parsers/retry.py:46](../libs/langchain/langchain_classic/output_parsers/retry_docs.md)
- **Methods**: 

### Functions

#### `OutputType`

- **Type**: function
- **Description**: Function: OutputType
- **Line**: 314
- **Reference**: [libs/langchain/langchain_classic/output_parsers/retry.py:314](../libs/langchain/langchain_classic/output_parsers/retry_docs.md)
- **Arguments**: `self`

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 309
- **Reference**: [libs/langchain/langchain_classic/output_parsers/retry.py:309](../libs/langchain/langchain_classic/output_parsers/retry_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Create a RetryWithErrorOutputParser from an LLM.

Args:
    llm: The LLM to use to retry the completion.
    parser: The parser to use to parse the output.
    prompt: The prompt to use to retry the c
- **Line**: 212
- **Reference**: [libs/langchain/langchain_classic/output_parsers/retry.py:212](../libs/langchain/langchain_classic/output_parsers/retry_docs.md)
- **Arguments**: `cls`, `llm`, `parser`, `prompt`, `max_retries`

#### `get_format_instructions`

- **Type**: function
- **Description**: Function: get_format_instructions
- **Line**: 305
- **Reference**: [libs/langchain/langchain_classic/output_parsers/retry.py:305](../libs/langchain/langchain_classic/output_parsers/retry_docs.md)
- **Arguments**: `self`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 300
- **Reference**: [libs/langchain/langchain_classic/output_parsers/retry.py:300](../libs/langchain/langchain_classic/output_parsers/retry_docs.md)
- **Arguments**: `self`, `completion`

#### `parse_with_prompt`

- **Type**: function
- **Description**: Function: parse_with_prompt
- **Line**: 234
- **Reference**: [libs/langchain/langchain_classic/output_parsers/retry.py:234](../libs/langchain/langchain_classic/output_parsers/retry_docs.md)
- **Arguments**: `self`, `completion`, `prompt_value`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.prompt_values.PromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.PromptValue

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `langchain_core.runnables.RunnableSerializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableSerializable

#### `pydantic.SkipValidation`

- **Type**: import
- **Description**: Imported module or function: pydantic.SkipValidation

#### `typing.Annotated`

- **Type**: import
- **Description**: Imported module or function: typing.Annotated

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TypeVar`

- **Type**: import
- **Description**: Imported module or function: typing.TypeVar

#### `typing_extensions.TypedDict`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.TypedDict

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Above`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Completion`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Details`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Differs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Legacy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `OutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `PromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Retry`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `SkipValidation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `Wrap`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `again`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `another`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `aparse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `aparse_with_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `arun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `back`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py

#### `called`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/output_parsers/retry.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
