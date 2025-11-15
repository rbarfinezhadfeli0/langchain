# Keywords: libs/core/langchain_core/prompts/dict.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompts/dict.py`.

---

### Classs

#### `DictPromptTemplate`

- **Type**: class
- **Description**: Template represented by a dict.

Recognizes variables in f-string or mustache formatted string dict values. Does NOT
recognize variables in dict keys. Applies recursively.
- **Line**: 18
- **Reference**: [libs/core/langchain_core/prompts/dict.py:18](../libs/core/langchain_core/prompts/dict_docs.md)
- **Methods**: `input_variables`, `format`, `invoke`, `_prompt_type`, `_serialized`, `is_lc_serializable`, `get_lc_namespace`, `pretty_repr`

### Functions

#### `_get_input_variables`

- **Type**: function
- **Description**: Function: _get_input_variables
- **Line**: 96
- **Reference**: [libs/core/langchain_core/prompts/dict.py:96](../libs/core/langchain_core/prompts/dict_docs.md)
- **Arguments**: `template`, `template_format`

#### `_insert_input_variables`

- **Type**: function
- **Description**: Function: _insert_input_variables
- **Line**: 114
- **Reference**: [libs/core/langchain_core/prompts/dict.py:114](../libs/core/langchain_core/prompts/dict_docs.md)
- **Arguments**: `template`, `inputs`, `template_format`

#### `_prompt_type`

- **Type**: function
- **Description**: Function: _prompt_type
- **Line**: 63
- **Reference**: [libs/core/langchain_core/prompts/dict.py:63](../libs/core/langchain_core/prompts/dict_docs.md)
- **Arguments**: `self`

#### `_serialized`

- **Type**: function
- **Description**: Function: _serialized
- **Line**: 67
- **Reference**: [libs/core/langchain_core/prompts/dict.py:67](../libs/core/langchain_core/prompts/dict_docs.md)
- **Arguments**: `self`

#### `format`

- **Type**: function
- **Description**: Format the prompt with the inputs.

Returns:
    A formatted dict.
- **Line**: 33
- **Reference**: [libs/core/langchain_core/prompts/dict.py:33](../libs/core/langchain_core/prompts/dict_docs.md)
- **Arguments**: `self`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain_core", "prompts", "dict"]`
- **Line**: 76
- **Reference**: [libs/core/langchain_core/prompts/dict.py:76](../libs/core/langchain_core/prompts/dict_docs.md)
- **Arguments**: `cls`

#### `input_variables`

- **Type**: function
- **Description**: Template input variables.
- **Line**: 29
- **Reference**: [libs/core/langchain_core/prompts/dict.py:29](../libs/core/langchain_core/prompts/dict_docs.md)
- **Arguments**: `self`

#### `invoke`

- **Type**: function
- **Description**: Function: invoke
- **Line**: 50
- **Reference**: [libs/core/langchain_core/prompts/dict.py:50](../libs/core/langchain_core/prompts/dict_docs.md)
- **Arguments**: `self`, `input`, `config`

#### `is_lc_serializable`

- **Type**: function
- **Description**: Return `True` as this class is serializable.
- **Line**: 71
- **Reference**: [libs/core/langchain_core/prompts/dict.py:71](../libs/core/langchain_core/prompts/dict_docs.md)
- **Arguments**: `cls`

#### `pretty_repr`

- **Type**: function
- **Description**: Human-readable representation.

Args:
    html: Whether to format as HTML.

Returns:
    Human-readable representation.
- **Line**: 84
- **Reference**: [libs/core/langchain_core/prompts/dict.py:84](../libs/core/langchain_core/prompts/dict_docs.md)
- **Arguments**: `self`

### Imports

#### `functools.cached_property`

- **Type**: import
- **Description**: Imported module or function: functools.cached_property

#### `langchain_core.load.dumpd`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.dumpd

#### `langchain_core.prompts.string.DEFAULT_FORMATTER_MAPPING`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.DEFAULT_FORMATTER_MAPPING

#### `langchain_core.prompts.string.get_template_variables`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.get_template_variables

#### `langchain_core.runnables.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableConfig

#### `langchain_core.runnables.RunnableSerializable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnableSerializable

#### `langchain_core.runnables.config.ensure_config`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.ensure_config

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

#### `warnings`

- **Type**: import
- **Description**: Imported module or function: warnings

### Identifiers

#### `Applies`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Does`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Recognizes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Specifying`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Template`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `_call_with_config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `abundance`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `aformat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `cached_property`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `caution`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `dumpd`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `elif`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `ensure_config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `environments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `file`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `formatted`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `formatted_v`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `formatter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `functools`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `get_template_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `html`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `image`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `image_url`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/dict.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
