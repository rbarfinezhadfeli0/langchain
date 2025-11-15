# Keywords: libs/core/langchain_core/example_selectors/length_based.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/example_selectors/length_based.py`.

---

### Classs

#### `LengthBasedExampleSelector`

- **Type**: class
- **Description**: Select examples based on length.
- **Line**: 17
- **Reference**: [libs/core/langchain_core/example_selectors/length_based.py:17](../libs/core/langchain_core/example_selectors/length_based_docs.md)
- **Methods**: `add_example`, `post_init`, `select_examples`

### Functions

#### `_get_length_based`

- **Type**: function
- **Description**: Function: _get_length_based
- **Line**: 13
- **Reference**: [libs/core/langchain_core/example_selectors/length_based.py:13](../libs/core/langchain_core/example_selectors/length_based_docs.md)
- **Arguments**: `text`

#### `add_example`

- **Type**: function
- **Description**: Add new example to list.

Args:
    example: A dictionary with keys as input variables
        and values as their values.
- **Line**: 35
- **Reference**: [libs/core/langchain_core/example_selectors/length_based.py:35](../libs/core/langchain_core/example_selectors/length_based_docs.md)
- **Arguments**: `self`, `example`

#### `post_init`

- **Type**: function
- **Description**: Validate that the examples are formatted correctly.
- **Line**: 56
- **Reference**: [libs/core/langchain_core/example_selectors/length_based.py:56](../libs/core/langchain_core/example_selectors/length_based_docs.md)
- **Arguments**: `self`

#### `select_examples`

- **Type**: function
- **Description**: Select which examples to use based on the input lengths.

Args:
    input_variables: A dictionary with keys as input variables
       and values as their values.

Returns:
    A list of examples to in
- **Line**: 64
- **Reference**: [libs/core/langchain_core/example_selectors/length_based.py:64](../libs/core/langchain_core/example_selectors/length_based_docs.md)
- **Arguments**: `self`, `input_variables`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain_core.example_selectors.base.BaseExampleSelector`

- **Type**: import
- **Description**: Imported module or function: langchain_core.example_selectors.base.BaseExampleSelector

#### `langchain_core.prompts.prompt.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.prompt.PromptTemplate

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `typing_extensions.Self`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.Self

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `BaseExampleSelector`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `Length`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `Select`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `aadd_example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `aselect_examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `beyond`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `count`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `each`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `example_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `example_selectors`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `example_text_lengths`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `expects`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `formatted`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `get_text_length`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `include`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `input_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `join`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py

#### `keys`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/length_based.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
