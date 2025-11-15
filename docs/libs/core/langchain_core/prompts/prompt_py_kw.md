# Keywords: libs/core/langchain_core/prompts/prompt.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompts/prompt.py`.

---

### Classs

#### `PromptTemplate`

- **Type**: class
- **Description**: Prompt template for a language model.

A prompt template consists of a string template. It accepts a set of parameters
from the user that can be used to generate a prompt for a language model.

The te
- **Line**: 24
- **Reference**: [libs/core/langchain_core/prompts/prompt.py:24](../libs/core/langchain_core/prompts/prompt_docs.md)
- **Methods**: `lc_attributes`, `get_lc_namespace`, `pre_init_validation`, `get_input_schema`, `__add__`, `_prompt_type`, `format`, `from_examples`, `from_file`, `from_template`

### Functions

#### `__add__`

- **Type**: function
- **Description**: Override the + operator to allow for combining prompt templates.

Raises:
    ValueError: If the template formats are not f-string or if there are
        conflicting partial variables.
    NotImpleme
- **Line**: 139
- **Reference**: [libs/core/langchain_core/prompts/prompt.py:139](../libs/core/langchain_core/prompts/prompt_docs.md)
- **Arguments**: `self`, `other`

#### `_prompt_type`

- **Type**: function
- **Description**: Return the prompt type key.
- **Line**: 184
- **Reference**: [libs/core/langchain_core/prompts/prompt.py:184](../libs/core/langchain_core/prompts/prompt_docs.md)
- **Arguments**: `self`

#### `format`

- **Type**: function
- **Description**: Format the prompt with the inputs.

Args:
    **kwargs: Any arguments to be passed to the prompt template.

Returns:
    A formatted string.
- **Line**: 188
- **Reference**: [libs/core/langchain_core/prompts/prompt.py:188](../libs/core/langchain_core/prompts/prompt_docs.md)
- **Arguments**: `self`

#### `from_examples`

- **Type**: function
- **Description**: Take examples in list format with prefix and suffix to create a prompt.

Intended to be used as a way to dynamically create a prompt from examples.

Args:
    examples: List of examples to use in the 
- **Line**: 201
- **Reference**: [libs/core/langchain_core/prompts/prompt.py:201](../libs/core/langchain_core/prompts/prompt_docs.md)
- **Arguments**: `cls`, `examples`, `suffix`, `input_variables`, `example_separator`, `prefix`

#### `from_file`

- **Type**: function
- **Description**: Load a prompt from a file.

Args:
    template_file: The path to the file containing the prompt template.
    encoding: The encoding system for opening the template file.
        If not provided, will
- **Line**: 232
- **Reference**: [libs/core/langchain_core/prompts/prompt.py:232](../libs/core/langchain_core/prompts/prompt_docs.md)
- **Arguments**: `cls`, `template_file`, `encoding`

#### `from_template`

- **Type**: function
- **Description**: Load a prompt template from a template.

*Security warning*:
    Prefer using `template_format="f-string"` instead of
    `template_format="jinja2"`, or make sure to NEVER accept jinja2 templates
    
- **Line**: 252
- **Reference**: [libs/core/langchain_core/prompts/prompt.py:252](../libs/core/langchain_core/prompts/prompt_docs.md)
- **Arguments**: `cls`, `template`

#### `get_input_schema`

- **Type**: function
- **Description**: Get the input schema for the prompt.

Args:
    config: The runnable configuration.

Returns:
    The input schema for the prompt.
- **Line**: 125
- **Reference**: [libs/core/langchain_core/prompts/prompt.py:125](../libs/core/langchain_core/prompts/prompt_docs.md)
- **Arguments**: `self`, `config`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "prompts", "prompt"]`
- **Line**: 68
- **Reference**: [libs/core/langchain_core/prompts/prompt.py:68](../libs/core/langchain_core/prompts/prompt_docs.md)
- **Arguments**: `cls`

#### `lc_attributes`

- **Type**: function
- **Description**: Function: lc_attributes
- **Line**: 61
- **Reference**: [libs/core/langchain_core/prompts/prompt.py:61](../libs/core/langchain_core/prompts/prompt_docs.md)
- **Arguments**: `self`

#### `pre_init_validation`

- **Type**: function
- **Description**: Check that template and input variables are consistent.
- **Line**: 88
- **Reference**: [libs/core/langchain_core/prompts/prompt.py:88](../libs/core/langchain_core/prompts/prompt_docs.md)
- **Arguments**: `cls`, `values`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.prompts.string.DEFAULT_FORMATTER_MAPPING`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.DEFAULT_FORMATTER_MAPPING

#### `langchain_core.prompts.string.PromptTemplateFormat`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.PromptTemplateFormat

#### `langchain_core.prompts.string.StringPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.StringPromptTemplate

#### `langchain_core.prompts.string.check_valid_template`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.check_valid_template

#### `langchain_core.prompts.string.get_template_variables`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.get_template_variables

#### `langchain_core.prompts.string.mustache_schema`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.string.mustache_schema

#### `langchain_core.runnables.config.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.RunnableConfig

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

### Identifiers

#### `Allow`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Despite`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Generally`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Instantiation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Intended`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Jinja2`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Mustache`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `NEVER`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Options`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Prefer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `PromptTemplateFormat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `SandboxedEnvironment`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Security`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `StringPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Take`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Unsupported`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `ValidationError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `_merge_partial_and_user_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `accept`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `accepts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/prompt.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
