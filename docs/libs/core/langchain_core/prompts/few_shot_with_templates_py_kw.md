# Keywords: libs/core/langchain_core/prompts/few_shot_with_templates.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompts/few_shot_with_templates.py`.

---

### Classs

#### `FewShotPromptWithTemplates`

- **Type**: class
- **Description**: Prompt template that contains few shot examples.
- **Line**: 17
- **Reference**: [libs/core/langchain_core/prompts/few_shot_with_templates.py:17](../libs/core/langchain_core/prompts/few_shot_with_templates_docs.md)
- **Methods**: `get_lc_namespace`, `check_examples_and_selector`, `template_is_valid`, `_get_examples`, `format`, `_prompt_type`, `save`

### Functions

#### `_get_examples`

- **Type**: function
- **Description**: Function: _get_examples
- **Line**: 101
- **Reference**: [libs/core/langchain_core/prompts/few_shot_with_templates.py:101](../libs/core/langchain_core/prompts/few_shot_with_templates_docs.md)
- **Arguments**: `self`

#### `_prompt_type`

- **Type**: function
- **Description**: Return the prompt type key.
- **Line**: 207
- **Reference**: [libs/core/langchain_core/prompts/few_shot_with_templates.py:207](../libs/core/langchain_core/prompts/few_shot_with_templates_docs.md)
- **Arguments**: `self`

#### `check_examples_and_selector`

- **Type**: function
- **Description**: Check that one and only one of examples/example_selector are provided.
- **Line**: 58
- **Reference**: [libs/core/langchain_core/prompts/few_shot_with_templates.py:58](../libs/core/langchain_core/prompts/few_shot_with_templates_docs.md)
- **Arguments**: `cls`, `values`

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
```
- **Line**: 115
- **Reference**: [libs/core/langchain_core/prompts/few_shot_with_templates.py:115](../libs/core/langchain_core/prompts/few_shot_with_templates_docs.md)
- **Arguments**: `self`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "prompts", "few_shot_with_templates"]`
- **Line**: 48
- **Reference**: [libs/core/langchain_core/prompts/few_shot_with_templates.py:48](../libs/core/langchain_core/prompts/few_shot_with_templates_docs.md)
- **Arguments**: `cls`

#### `save`

- **Type**: function
- **Description**: Save the prompt to a file.

Args:
    file_path: The path to save the prompt to.

Raises:
    ValueError: If example_selector is provided.
- **Line**: 211
- **Reference**: [libs/core/langchain_core/prompts/few_shot_with_templates.py:211](../libs/core/langchain_core/prompts/few_shot_with_templates_docs.md)
- **Arguments**: `self`, `file_path`

#### `template_is_valid`

- **Type**: function
- **Description**: Check that prefix, suffix, and input variables are consistent.
- **Line**: 73
- **Reference**: [libs/core/langchain_core/prompts/few_shot_with_templates.py:73](../libs/core/langchain_core/prompts/few_shot_with_templates_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_core.prompts.prompt.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.prompt.PromptTemplate

#### `langchain_core.prompts.string.DEFAULT_FORMATTER_MAPPING`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.DEFAULT_FORMATTER_MAPPING

#### `langchain_core.prompts.string.PromptTemplateFormat`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.PromptTemplateFormat

#### `langchain_core.prompts.string.StringPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.StringPromptTemplate

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.Self`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.Self

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `ExampleSelector`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Options`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `PromptTemplateFormat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Saving`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `StringPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `_aget_examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `_merge_partial_and_user_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `aformat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `aselect_examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `block`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `choose`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `consistent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `contains`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `currently`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/few_shot_with_templates.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
