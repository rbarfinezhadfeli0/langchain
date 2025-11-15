# Keywords: libs/core/langchain_core/output_parsers/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/output_parsers/base.py`.

---

### Classs

#### `BaseGenerationOutputParser`

- **Type**: class
- **Description**: Base class to parse the output of an LLM call.
- **Line**: 63
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:63](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Methods**: `InputType`, `OutputType`, `invoke`

#### `BaseLLMOutputParser`

- **Type**: class
- **Description**: Abstract base class for parsing the outputs of a model.
- **Line**: 29
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:29](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Methods**: `parse_result`

#### `BaseOutputParser`

- **Type**: class
- **Description**: Base class to parse the output of an LLM call.

Output parsers help structure language model responses.

Example:
    ```python
    # Implement a simple boolean output parser


    class BooleanOutput
- **Line**: 129
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:129](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Methods**: `InputType`, `OutputType`, `invoke`, `parse_result`, `parse`, `parse_with_prompt`, `get_format_instructions`, `_type`, `dict`

### Functions

#### `InputType`

- **Type**: function
- **Description**: Return the input type for the parser.
- **Line**: 166
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:166](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Arguments**: `self`

#### `OutputType`

- **Type**: function
- **Description**: Return the output type for the parser.

This property is inferred from the first type argument of the class.

Raises:
    TypeError: If the class doesn't have an inferable `OutputType`.
- **Line**: 172
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:172](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Arguments**: `self`

#### `_type`

- **Type**: function
- **Description**: Return the output parser type for serialization.
- **Line**: 323
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:323](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Arguments**: `self`

#### `dict`

- **Type**: function
- **Description**: Return dictionary representation of output parser.
- **Line**: 331
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:331](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Arguments**: `self`

#### `get_format_instructions`

- **Type**: function
- **Description**: Instructions on how the LLM output should be formatted.
- **Line**: 318
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:318](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Arguments**: `self`

#### `invoke`

- **Type**: function
- **Description**: Function: invoke
- **Line**: 193
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:193](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Arguments**: `self`, `input`, `config`

#### `parse`

- **Type**: function
- **Description**: Parse a single string model output into some structure.

Args:
    text: String output of a language model.

Returns:
    Structured output.
- **Line**: 257
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:257](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Arguments**: `self`, `text`

#### `parse_result`

- **Type**: function
- **Description**: Parse a list of candidate model `Generation` objects into a specific format.

The return value is parsed from only the first `Generation` in the result, which
    is assumed to be the highest-likeliho
- **Line**: 239
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:239](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Arguments**: `self`, `result`

#### `parse_with_prompt`

- **Type**: function
- **Description**: Parse the output of an LLM call with the input prompt for context.

The prompt is largely provided in the event the `OutputParser` wants
to retry or fix the output in some way, and needs information f
- **Line**: 298
- **Reference**: [libs/core/langchain_core/output_parsers/base.py:298](../libs/core/langchain_core/output_parsers/base_docs.md)
- **Arguments**: `self`, `completion`, `prompt`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

#### `langchain_core.language_models.LanguageModelOutput`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LanguageModelOutput

#### `langchain_core.messages.AnyMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AnyMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.Generation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.Generation

#### `langchain_core.prompt_values.PromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.PromptValue

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableConfig

#### `langchain_core.runnables.RunnableSerializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableSerializable

#### `langchain_core.runnables.config.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.run_in_executor

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.Generic`

- **Type**: import
- **Description**: Imported module or function: typing.Generic

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing.TypeVar`

- **Type**: import
- **Description**: Imported module or function: typing.TypeVar

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `BooleanOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Generations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Implement`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Instructions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `LanguageModelOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `OutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `OutputParserLike`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `PromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Structured`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `__pydantic_generic_metadata__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `_acall_with_config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `_call_with_config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/output_parsers/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
