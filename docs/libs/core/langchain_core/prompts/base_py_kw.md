# Keywords: libs/core/langchain_core/prompts/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompts/base.py`.

---

### Classs

#### `BasePromptTemplate`

- **Type**: class
- **Description**: Base class for all prompt templates, returning a prompt.
- **Line**: 44
- **Reference**: [libs/core/langchain_core/prompts/base.py:44](../libs/core/langchain_core/prompts/base_docs.md)
- **Methods**: `validate_variable_names`, `get_lc_namespace`, `is_lc_serializable`, `_serialized`, `OutputType`, `get_input_schema`, `_validate_input`, `_format_prompt_with_error_handling`, `invoke`, `format_prompt`

### Functions

#### `OutputType`

- **Type**: function
- **Description**: Return the output type of the prompt.
- **Line**: 129
- **Reference**: [libs/core/langchain_core/prompts/base.py:129](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `self`

#### `_format_prompt_with_error_handling`

- **Type**: function
- **Description**: Function: _format_prompt_with_error_handling
- **Line**: 189
- **Reference**: [libs/core/langchain_core/prompts/base.py:189](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `self`, `inner_input`

#### `_get_document_info`

- **Type**: function
- **Description**: Function: _get_document_info
- **Line**: 390
- **Reference**: [libs/core/langchain_core/prompts/base.py:390](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `doc`, `prompt`

#### `_merge_partial_and_user_variables`

- **Type**: function
- **Description**: Function: _merge_partial_and_user_variables
- **Line**: 289
- **Reference**: [libs/core/langchain_core/prompts/base.py:289](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `self`

#### `_prompt_type`

- **Type**: function
- **Description**: Return the prompt type key.
- **Line**: 329
- **Reference**: [libs/core/langchain_core/prompts/base.py:329](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `self`

#### `_serialized`

- **Type**: function
- **Description**: Function: _serialized
- **Line**: 124
- **Reference**: [libs/core/langchain_core/prompts/base.py:124](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `self`

#### `_validate_input`

- **Type**: function
- **Description**: Function: _validate_input
- **Line**: 155
- **Reference**: [libs/core/langchain_core/prompts/base.py:155](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `self`, `inner_input`

#### `dict`

- **Type**: function
- **Description**: Return dictionary representation of prompt.

Args:
    **kwargs: Any additional arguments to pass to the dictionary.

Returns:
    Dictionary representation of the prompt.
- **Line**: 333
- **Reference**: [libs/core/langchain_core/prompts/base.py:333](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `self`

#### `format`

- **Type**: function
- **Description**: Format the prompt with the inputs.

Args:
    **kwargs: Any arguments to be passed to the prompt template.

Returns:
    A formatted string.

Example:
    ```python
    prompt.format(variable1="foo")

- **Line**: 297
- **Reference**: [libs/core/langchain_core/prompts/base.py:297](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `self`

#### `format_document`

- **Type**: function
- **Description**: Format a document into a string based on a prompt template.

First, this pulls information from the document from two sources:

1. `page_content`:
    This takes the information from the `document.pag
- **Line**: 408
- **Reference**: [libs/core/langchain_core/prompts/base.py:408](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `doc`, `prompt`

#### `format_prompt`

- **Type**: function
- **Description**: Create `PromptValue`.

Args:
    **kwargs: Any arguments to be passed to the prompt template.

Returns:
    The output of the prompt.
- **Line**: 252
- **Reference**: [libs/core/langchain_core/prompts/base.py:252](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `self`

#### `get_input_schema`

- **Type**: function
- **Description**: Get the input schema for the prompt.

Args:
    config: Configuration for the prompt.

Returns:
    The input schema for the prompt.
- **Line**: 134
- **Reference**: [libs/core/langchain_core/prompts/base.py:134](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `self`, `config`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "schema", "prompt_template"]`
- **Line**: 106
- **Reference**: [libs/core/langchain_core/prompts/base.py:106](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `cls`

#### `invoke`

- **Type**: function
- **Description**: Invoke the prompt.

Args:
    input: Input to the prompt.
    config: Configuration for the prompt.

Returns:
    The output of the prompt.
- **Line**: 200
- **Reference**: [libs/core/langchain_core/prompts/base.py:200](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `self`, `input`, `config`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 115
- **Reference**: [libs/core/langchain_core/prompts/base.py:115](../libs/core/langchain_core/prompts/base_docs.md)
- **Arguments**: `cls`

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

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

#### `functools.cached_property`

- **Type**: import
- **Description**: Imported module or function: functools.cached_property

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.exceptions.ErrorCode`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.ErrorCode

#### `langchain_core.exceptions.create_message`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.create_message

#### `langchain_core.load.dumpd`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.dumpd

#### `langchain_core.output_parsers.base.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.base.BaseOutputParser

#### `langchain_core.prompt_values.ChatPromptValueConcrete`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.ChatPromptValueConcrete

#### `langchain_core.prompt_values.PromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.PromptValue

#### `langchain_core.prompt_values.StringPromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.StringPromptValue

#### `langchain_core.runnables.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableConfig

#### `langchain_core.runnables.RunnableSerializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableSerializable

#### `langchain_core.runnables.config.ensure_config`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.ensure_config

#### `langchain_core.utils.pydantic.create_model_v2`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pydantic.create_model_v2

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `ChatPromptValueConcrete`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `ErrorCode`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Fetch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `FormatOutputType`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `MessagePlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Page`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Partial`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `PromptInput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `PromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
