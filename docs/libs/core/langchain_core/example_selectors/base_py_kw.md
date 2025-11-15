# Keywords: libs/core/langchain_core/example_selectors/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/example_selectors/base.py`.

---

### Classs

#### `BaseExampleSelector`

- **Type**: class
- **Description**: Interface for selecting examples to include in prompts.
- **Line**: 9
- **Reference**: [libs/core/langchain_core/example_selectors/base.py:9](../libs/core/langchain_core/example_selectors/base_docs.md)
- **Methods**: `add_example`, `select_examples`

### Functions

#### `add_example`

- **Type**: function
- **Description**: Add new example to store.

Args:
    example: A dictionary with keys as input variables
        and values as their values.

Returns:
    Any return value.
- **Line**: 13
- **Reference**: [libs/core/langchain_core/example_selectors/base.py:13](../libs/core/langchain_core/example_selectors/base_docs.md)
- **Arguments**: `self`, `example`

#### `select_examples`

- **Type**: function
- **Description**: Select which examples to use based on the inputs.

Args:
    input_variables: A dictionary with keys as input variables
        and values as their values.

Returns:
    A list of examples.
- **Line**: 37
- **Reference**: [libs/core/langchain_core/example_selectors/base.py:37](../libs/core/langchain_core/example_selectors/base_docs.md)
- **Arguments**: `self`, `input_variables`

### Imports

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `langchain_core.runnables.run_in_executor`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.run_in_executor

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `Interface`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `Select`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `aadd_example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `aselect_examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `based`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `examples`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `include`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `input_variables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `keys`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `prompts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `run_in_executor`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `runnables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `select`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `selecting`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `self`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `store`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `their`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `typing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `value`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `values`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `variables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `which`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py

#### `with`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/example_selectors/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
