# Keywords: libs/core/langchain_core/prompts/image.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompts/image.py`.

---

### Classs

#### `ImagePromptTemplate`

- **Type**: class
- **Description**: Image prompt template for a multimodal model.
- **Line**: 16
- **Reference**: [libs/core/langchain_core/prompts/image.py:16](../libs/core/langchain_core/prompts/image_docs.md)
- **Methods**: `__init__`, `_prompt_type`, `get_lc_namespace`, `format_prompt`, `format`, `pretty_repr`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create an image prompt template.

Raises:
    ValueError: If the input variables contain `'url'`, `'path'`, or
        `'detail'`.
- **Line**: 25
- **Reference**: [libs/core/langchain_core/prompts/image.py:25](../libs/core/langchain_core/prompts/image_docs.md)
- **Arguments**: `self`

#### `_prompt_type`

- **Type**: function
- **Description**: Return the prompt type key.
- **Line**: 46
- **Reference**: [libs/core/langchain_core/prompts/image.py:46](../libs/core/langchain_core/prompts/image_docs.md)
- **Arguments**: `self`

#### `format`

- **Type**: function
- **Description**: Format the prompt with the inputs.

Args:
    **kwargs: Any arguments to be passed to the prompt template.

Returns:
    A formatted string.

Raises:
    ValueError: If the url is not provided.
    Va
- **Line**: 81
- **Reference**: [libs/core/langchain_core/prompts/image.py:81](../libs/core/langchain_core/prompts/image_docs.md)
- **Arguments**: `self`

#### `format_prompt`

- **Type**: function
- **Description**: Format the prompt with the inputs.

Args:
    **kwargs: Any arguments to be passed to the prompt template.

Returns:
    A formatted string.
- **Line**: 59
- **Reference**: [libs/core/langchain_core/prompts/image.py:59](../libs/core/langchain_core/prompts/image_docs.md)
- **Arguments**: `self`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "prompts", "image"]`
- **Line**: 51
- **Reference**: [libs/core/langchain_core/prompts/image.py:51](../libs/core/langchain_core/prompts/image_docs.md)
- **Arguments**: `cls`

#### `pretty_repr`

- **Type**: function
- **Description**: Return a pretty representation of the prompt.

Args:
    html: Whether to return an html formatted string.

Returns:
    A pretty representation of the prompt.
- **Line**: 142
- **Reference**: [libs/core/langchain_core/prompts/image.py:142](../libs/core/langchain_core/prompts/image_docs.md)
- **Arguments**: `self`, `html`

### Imports

#### `langchain_core.prompt_values.ImagePromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.ImagePromptValue

#### `langchain_core.prompt_values.ImageURL`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.ImageURL

#### `langchain_core.prompt_values.PromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.PromptValue

#### `langchain_core.prompts.base.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.base.BasePromptTemplate

#### `langchain_core.prompts.string.DEFAULT_FORMATTER_MAPPING`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.DEFAULT_FORMATTER_MAPPING

#### `langchain_core.prompts.string.PromptTemplateFormat`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.PromptTemplateFormat

#### `langchain_core.runnables.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.run_in_executor

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Image`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `ImagePromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `ImageURL`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Loading`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Options`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `PromptTemplateFormat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `PromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `TRY004`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Template`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `aformat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `aformat_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `contain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `detail`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `formatted`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py

#### `here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/image.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
