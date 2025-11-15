# Keywords: libs/core/langchain_core/prompts/string.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/prompts/string.py`.

---

### Classs

#### `StringPromptTemplate`

- **Type**: class
- **Description**: String prompt that exposes the format method, returning a prompt.
- **Line**: 279
- **Reference**: [libs/core/langchain_core/prompts/string.py:279](../libs/core/langchain_core/prompts/string_docs.md)
- **Methods**: `get_lc_namespace`, `format_prompt`, `pretty_repr`, `pretty_print`

### Functions

#### `_create_model_recursive`

- **Type**: function
- **Description**: Function: _create_model_recursive
- **Line**: 196
- **Reference**: [libs/core/langchain_core/prompts/string.py:196](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: `name`, `defs`

#### `_get_jinja2_variables_from_template`

- **Type**: function
- **Description**: Function: _get_jinja2_variables_from_template
- **Line**: 99
- **Reference**: [libs/core/langchain_core/prompts/string.py:99](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: `template`

#### `check_valid_template`

- **Type**: function
- **Description**: Check that template string is valid.

Args:
    template: The template string.
    template_format: The template format. Should be one of "f-string" or "jinja2".
    input_variables: The input variabl
- **Line**: 218
- **Reference**: [libs/core/langchain_core/prompts/string.py:218](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: `template`, `template_format`, `input_variables`

#### `format_prompt`

- **Type**: function
- **Description**: Format the prompt with the inputs.

Args:
    **kwargs: Any arguments to be passed to the prompt template.

Returns:
    A formatted string.
- **Line**: 291
- **Reference**: [libs/core/langchain_core/prompts/string.py:291](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: `self`

#### `get_lc_namespace`

- **Type**: function
- **Description**: Get the namespace of the LangChain object.

Returns:
    `["langchain", "prompts", "base"]`
- **Line**: 283
- **Reference**: [libs/core/langchain_core/prompts/string.py:283](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: `cls`

#### `get_template_variables`

- **Type**: function
- **Description**: Get the variables from the template.

Args:
    template: The template string.
    template_format: The template format. Should be one of "f-string" or "jinja2".

Returns:
    The variables from the t
- **Line**: 250
- **Reference**: [libs/core/langchain_core/prompts/string.py:250](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: `template`, `template_format`

#### `is_subsequence`

- **Type**: function
- **Description**: Return True if child is subsequence of parent.
- **Line**: 340
- **Reference**: [libs/core/langchain_core/prompts/string.py:340](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: `child`, `parent`

#### `jinja2_formatter`

- **Type**: function
- **Description**: Format a template using jinja2.

*Security warning*:
    As of LangChain 0.0.329, this method uses Jinja2's
    SandboxedEnvironment by default. However, this sand-boxing should
    be treated as a be
- **Line**: 32
- **Reference**: [libs/core/langchain_core/prompts/string.py:32](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: 

#### `mustache_formatter`

- **Type**: function
- **Description**: Format a template using mustache.

Args:
    template: The template string.
    **kwargs: The variables to format the template with.

Returns:
    The formatted string.
- **Line**: 111
- **Reference**: [libs/core/langchain_core/prompts/string.py:111](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: 

#### `mustache_schema`

- **Type**: function
- **Description**: Get the variables from a mustache template.

Args:
    template: The template string.

Returns:
    The variables from the template as a Pydantic model.
- **Line**: 157
- **Reference**: [libs/core/langchain_core/prompts/string.py:157](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: `template`

#### `mustache_template_vars`

- **Type**: function
- **Description**: Get the top-level variables from a mustache template.

For nested variables like `{{person.name}}`, only the top-level
key (`person`) is returned.

Args:
    template: The template string.

Returns:
 
- **Line**: 124
- **Reference**: [libs/core/langchain_core/prompts/string.py:124](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: `template`

#### `pretty_print`

- **Type**: function
- **Description**: Print a pretty representation of the prompt.
- **Line**: 335
- **Reference**: [libs/core/langchain_core/prompts/string.py:335](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: `self`

#### `pretty_repr`

- **Type**: function
- **Description**: Get a pretty representation of the prompt.

Args:
    html: Whether to return an HTML-formatted string.

Returns:
    A pretty representation of the prompt.
- **Line**: 313
- **Reference**: [libs/core/langchain_core/prompts/string.py:313](../libs/core/langchain_core/prompts/string_docs.md)
- **Arguments**: `self`, `html`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `jinja2.Environment`

- **Type**: import
- **Description**: Imported module or function: jinja2.Environment

#### `jinja2.meta`

- **Type**: import
- **Description**: Imported module or function: jinja2.meta

#### `jinja2.sandbox.SandboxedEnvironment`

- **Type**: import
- **Description**: Imported module or function: jinja2.sandbox.SandboxedEnvironment

#### `langchain_core.prompt_values.PromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.PromptValue

#### `langchain_core.prompt_values.StringPromptValue`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompt_values.StringPromptValue

#### `langchain_core.prompts.base.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.base.BasePromptTemplate

#### `langchain_core.utils.formatting.formatter`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.formatting.formatter

#### `langchain_core.utils.get_colored_text`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.get_colored_text

#### `langchain_core.utils.interactive_env.is_interactive_env`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.interactive_env.is_interactive_env

#### `langchain_core.utils.mustache`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.mustache

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `BasePrompt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Defs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Environment`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Extra`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Formatter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `However`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `IndexError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Issues`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Jinja2`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Missing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Print`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `PromptInput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `PromptTemplateFormat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `PromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `S701`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `SandboxedEnvironment`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Security`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `StringPromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Unsupported`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/prompts/string.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
