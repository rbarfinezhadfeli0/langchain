# Keywords: libs/partners/groq/tests/integration_tests/test_standard.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/groq/tests/integration_tests/test_standard.py`.

---

### Classs

#### `JsonSchemaTests`

- **Type**: class
- **Description**: Class definition: JsonSchemaTests
- **Line**: 64
- **Reference**: [libs/partners/groq/tests/integration_tests/test_standard.py:64](../libs/partners/groq/tests/integration_tests/test_standard_docs.md)
- **Methods**: `chat_model_class`, `chat_model_params`, `structured_output_kwargs`

#### `TestGroq`

- **Type**: class
- **Description**: Class definition: TestGroq
- **Line**: 18
- **Reference**: [libs/partners/groq/tests/integration_tests/test_standard.py:18](../libs/partners/groq/tests/integration_tests/test_standard_docs.md)
- **Methods**: `chat_model_class`, `chat_model_params`, `test_tool_message_histories_list_content`, `test_bind_runnables_as_tools`, `test_tool_calling`, `test_tool_calling_with_no_arguments`, `supports_json_mode`

### Functions

#### `chat_model_class`

- **Type**: function
- **Description**: Function: chat_model_class
- **Line**: 66
- **Reference**: [libs/partners/groq/tests/integration_tests/test_standard.py:66](../libs/partners/groq/tests/integration_tests/test_standard_docs.md)
- **Arguments**: `self`

#### `chat_model_params`

- **Type**: function
- **Description**: Function: chat_model_params
- **Line**: 70
- **Reference**: [libs/partners/groq/tests/integration_tests/test_standard.py:70](../libs/partners/groq/tests/integration_tests/test_standard_docs.md)
- **Arguments**: `self`

#### `structured_output_kwargs`

- **Type**: function
- **Description**: Function: structured_output_kwargs
- **Line**: 74
- **Reference**: [libs/partners/groq/tests/integration_tests/test_standard.py:74](../libs/partners/groq/tests/integration_tests/test_standard_docs.md)
- **Arguments**: `self`

#### `supports_json_mode`

- **Type**: function
- **Description**: Function: supports_json_mode
- **Line**: 56
- **Reference**: [libs/partners/groq/tests/integration_tests/test_standard.py:56](../libs/partners/groq/tests/integration_tests/test_standard_docs.md)
- **Arguments**: `self`

#### `test_bind_runnables_as_tools`

- **Type**: function
- **Description**: Function: test_bind_runnables_as_tools
- **Line**: 37
- **Reference**: [libs/partners/groq/tests/integration_tests/test_standard.py:37](../libs/partners/groq/tests/integration_tests/test_standard_docs.md)
- **Arguments**: `self`, `model`

#### `test_json_schema`

- **Type**: function
- **Description**: Function: test_json_schema
- **Line**: 61
- **Reference**: [libs/partners/groq/tests/integration_tests/test_standard.py:61](../libs/partners/groq/tests/integration_tests/test_standard_docs.md)
- **Arguments**: `schema_type`

#### `test_tool_calling`

- **Type**: function
- **Description**: Function: test_tool_calling
- **Line**: 42
- **Reference**: [libs/partners/groq/tests/integration_tests/test_standard.py:42](../libs/partners/groq/tests/integration_tests/test_standard_docs.md)
- **Arguments**: `self`, `model`

#### `test_tool_calling_with_no_arguments`

- **Type**: function
- **Description**: Function: test_tool_calling_with_no_arguments
- **Line**: 52
- **Reference**: [libs/partners/groq/tests/integration_tests/test_standard.py:52](../libs/partners/groq/tests/integration_tests/test_standard_docs.md)
- **Arguments**: `self`, `model`

#### `test_tool_message_histories_list_content`

- **Type**: function
- **Description**: Function: test_tool_message_histories_list_content
- **Line**: 28
- **Reference**: [libs/partners/groq/tests/integration_tests/test_standard.py:28](../libs/partners/groq/tests/integration_tests/test_standard_docs.md)
- **Arguments**: `self`, `model`, `my_adder_tool`

### Imports

#### `langchain_core.language_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseChatModel

#### `langchain_core.rate_limiters.InMemoryRateLimiter`

- **Type**: import
- **Description**: Imported module or function: langchain_core.rate_limiters.InMemoryRateLimiter

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_groq.ChatGroq`

- **Type**: import
- **Description**: Imported module or function: langchain_groq.ChatGroq

#### `langchain_tests.integration_tests.ChatModelIntegrationTests`

- **Type**: import
- **Description**: Imported module or function: langchain_tests.integration_tests.ChatModelIntegrationTests

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `typing.Literal`

- **Type**: import
- **Description**: Imported module or function: typing.Literal

### Identifiers

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `ChatGroq`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `ChatModelIntegrationTests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `Groq`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `InMemoryRateLimiter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `Retry`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `Standard`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `calling`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `count`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `delay`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `discussions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `flaky`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `github`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `have`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `https`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `implemented`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `inconsistent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `integration_tests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `interface`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `json_schema`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `langchain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `langchain_groq`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `langchain_tests`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `language_models`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `llama`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `mark`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `method`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `models`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `my_adder_tool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `openai`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `parametrize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `performance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `property`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py

#### `rate_limiter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/groq/tests/integration_tests/test_standard.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
