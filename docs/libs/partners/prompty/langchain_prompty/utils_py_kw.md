# Keywords: libs/partners/prompty/langchain_prompty/utils.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/prompty/langchain_prompty/utils.py`.

---

### Functions

#### `execute`

- **Type**: function
- **Description**: Execute a `Prompty`.

Args:
    prompt: The prompt to execute.
        Can be a path to a prompty file or a `Prompty` object.
    configuration: The configuration to use.
    parameters: The parameter
- **Line**: 220
- **Reference**: [libs/partners/prompty/langchain_prompty/utils.py:220](../libs/partners/prompty/langchain_prompty/utils_docs.md)
- **Arguments**: `prompt`, `configuration`, `parameters`, `inputs`, `raw`, `connection`

#### `load`

- **Type**: function
- **Description**: Load a prompty file and return a Prompty object.

Args:
    prompt_path: The path to the prompty file.
    configuration: The configuration to use. Defaults to `'default'`.

Returns:
    The Prompty o
- **Line**: 17
- **Reference**: [libs/partners/prompty/langchain_prompty/utils.py:17](../libs/partners/prompty/langchain_prompty/utils_docs.md)
- **Arguments**: `prompt_path`, `configuration`

#### `prepare`

- **Type**: function
- **Description**: Prepare the inputs for the prompty.

Args:
    prompt: The Prompty object.
    inputs: The inputs to the prompty. Defaults to `{}`.

Returns:
    The prepared inputs.
- **Line**: 121
- **Reference**: [libs/partners/prompty/langchain_prompty/utils.py:121](../libs/partners/prompty/langchain_prompty/utils_docs.md)
- **Arguments**: `prompt`, `inputs`

#### `run`

- **Type**: function
- **Description**: Run the prompty.

Args:
    prompt: The Prompty object.
    content: The content to run the prompty on.
    configuration: The configuration to use. Defaults to `{}`.
    parameters: The parameters to
- **Line**: 167
- **Reference**: [libs/partners/prompty/langchain_prompty/utils.py:167](../libs/partners/prompty/langchain_prompty/utils_docs.md)
- **Arguments**: `prompt`, `content`, `configuration`, `parameters`, `raw`

### Imports

#### `core.Frontmatter`

- **Type**: import
- **Description**: Imported module or function: core.Frontmatter

#### `core.InvokerFactory`

- **Type**: import
- **Description**: Imported module or function: core.InvokerFactory

#### `core.ModelSettings`

- **Type**: import
- **Description**: Imported module or function: core.ModelSettings

#### `core.Prompty`

- **Type**: import
- **Description**: Imported module or function: core.Prompty

#### `core.PropertySettings`

- **Type**: import
- **Description**: Imported module or function: core.PropertySettings

#### `core.SimpleModel`

- **Type**: import
- **Description**: Imported module or function: core.SimpleModel

#### `core.TemplateSettings`

- **Type**: import
- **Description**: Imported module or function: core.TemplateSettings

#### `core.param_hoisting`

- **Type**: import
- **Description**: Imported module or function: core.param_hoisting

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `traceback`

- **Type**: import
- **Description**: Imported module or function: traceback

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `Execute`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `Frontmatter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `InvokerFactory`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `ModelSettings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `NOOP`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `Prepare`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `Prompty`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `PropertySettings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `SimpleModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `TemplateSettings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `__fspath__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `absolute`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `account`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `body`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `caller`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `connection`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `core`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `current`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `denoting`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `directory`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `executing`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `executor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `extract_stack`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `file`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `file_path`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `filename`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `files`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `formalize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py

#### `frame`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/langchain_prompty/utils.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
