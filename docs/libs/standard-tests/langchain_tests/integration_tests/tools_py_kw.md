# Keywords: libs/standard-tests/langchain_tests/integration_tests/tools.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/standard-tests/langchain_tests/integration_tests/tools.py`.

---

### Classs

#### `ToolsIntegrationTests`

- **Type**: class
- **Description**: Base class for tools integration tests.
- **Line**: 9
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/tools.py:9](../libs/standard-tests/langchain_tests/integration_tests/tools_docs.md)
- **Methods**: `test_invoke_matches_output_schema`, `test_invoke_no_tool_call`

### Functions

#### `test_invoke_matches_output_schema`

- **Type**: function
- **Description**: Test invoke matches output schema.

If invoked with a `ToolCall`, the tool should return a valid `ToolMessage`
content.

If you have followed the [custom tool guide](https://python.langchain.com/docs/
- **Line**: 12
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/tools.py:12](../libs/standard-tests/langchain_tests/integration_tests/tools_docs.md)
- **Arguments**: `self`, `tool`

#### `test_invoke_no_tool_call`

- **Type**: function
- **Description**: Test invoke without `ToolCall`.

If invoked without a `ToolCall`, the tool can return anything
but it shouldn't throw an error.

If this test fails, your tool may not be handling the input you defined
- **Line**: 72
- **Reference**: [libs/standard-tests/langchain_tests/integration_tests/tools.py:72](../libs/standard-tests/langchain_tests/integration_tests/tools_docs.md)
- **Arguments**: `self`, `tool`

### Imports

#### `langchain_core.messages.ToolCall`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolCall

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_tests.unit_tests.tools.ToolsTests`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.unit_tests.tools.ToolsTests

### Identifiers

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `Integration`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `ToolsTests`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `ainvoked`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `always`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `anything`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `artifact`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `blocks`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `checks`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `content`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `content_and_artifact`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `correctly`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `custom_tools`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `debugging`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `defined`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `distinct`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `docs`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `doesn`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `fails`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `followed`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `guide`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `handled`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `handling`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `have`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `how_to`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `https`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py

#### `integration`

- **Type**: identifier
- **Description**: Identifier found in libs/standard-tests/langchain_tests/integration_tests/tools.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
