# Keywords: libs/standard-tests/langchain_tests/unit_tests/tools.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/standard-tests/langchain_tests/unit_tests/tools.py`.

---

### Classs

#### `ToolsTests`

- **Type**: class
- **Description**: Base class for testing tools.

This won't show in the documentation, but the docstrings will be inherited by
subclasses.
- **Line**: 16
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:16](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Methods**: `tool_constructor`, `tool_constructor_params`, `tool_invoke_params_example`, `tool`

#### `ToolsUnitTests`

- **Type**: class
- **Description**: Base class for tools unit tests.
- **Line**: 57
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:57](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Methods**: `init_from_env_params`, `test_init`, `test_init_from_env`, `test_has_name`, `test_has_input_schema`, `test_input_schema_matches_invoke_params`

### Functions

#### `init_from_env_params`

- **Type**: function
- **Description**: Init from env params.

Return env vars, init args, and expected instance attrs for initializing
from env vars.
- **Line**: 61
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:61](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Arguments**: `self`

#### `test_has_input_schema`

- **Type**: function
- **Description**: Tests that the tool has an input schema.

If this fails, add an `args_schema` to your tool.

See
[this guide](https://python.langchain.com/docs/how_to/custom_tools/#subclass-basetool)
and see how `Cal
- **Line**: 102
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:102](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Arguments**: `self`, `tool`

#### `test_has_name`

- **Type**: function
- **Description**: Tests that the tool has a name attribute to pass to chat models.

If this fails, add a `name` parameter to your tool.
- **Line**: 95
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:95](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Arguments**: `self`, `tool`

#### `test_init`

- **Type**: function
- **Description**: Test init.

Test that the tool can be initialized with `tool_constructor` and
`tool_constructor_params`. If this fails, check that the
keyword args defined in `tool_constructor_params` are valid.
- **Line**: 69
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:69](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Arguments**: `self`

#### `test_init_from_env`

- **Type**: function
- **Description**: Test that the tool can be initialized from environment variables.
- **Line**: 82
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:82](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Arguments**: `self`

#### `test_input_schema_matches_invoke_params`

- **Type**: function
- **Description**: Tests that the provided example params match the declared input schema.

If this fails, update the `tool_invoke_params_example` attribute to match
the input schema (`args_schema`) of the tool.
- **Line**: 114
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:114](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Arguments**: `self`, `tool`

#### `tool`

- **Type**: function
- **Description**: Tool fixture.
- **Line**: 44
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:44](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Arguments**: `self`

#### `tool_constructor`

- **Type**: function
- **Description**: Returns a class or instance of a tool to be tested.
- **Line**: 25
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:25](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Arguments**: `self`

#### `tool_constructor_params`

- **Type**: function
- **Description**: Returns a dictionary of parameters to pass to the tool constructor.
- **Line**: 30
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:30](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Arguments**: `self`

#### `tool_invoke_params_example`

- **Type**: function
- **Description**: Returns a dictionary representing the "args" of an example tool call.

This should NOT be a `ToolCall` dict - it should not have
`{"name", "id", "args"}` keys.
- **Line**: 35
- **Reference**: [libs/standard-tests/langchain_tests/unit_tests/tools.py:35](../libs/standard-tests/langchain_tests/unit_tests/tools_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_tests.base.BaseStandardTests`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.base.BaseStandardTests

#### `os`

- **Type**: import
- **Description**: Imported module or function: os

#### `pydantic.SecretStr`

- **Type**: import
- **Description**: Imported module or function: pydantic.SecretStr

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `unittest.mock`

- **Type**: import
- **Description**: Imported module or function: unittest.mock

### Identifiers

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `BaseStandardTests`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `CalculatorInput`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `CustomCalculatorTool`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `Init`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `SecretStr`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `Tools`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `abstractmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `args_schema`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `attrs`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `basetool`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `configured`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `constructor`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `custom_tools`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `declared`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `defined`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `docstrings`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `documentation`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `empty`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `env_params`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `environ`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `environment`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `example`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/unit_tests/tools.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
