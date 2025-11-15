# Keywords: libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py`.

---

### Classs

#### `Data`

- **Type**: class
- **Description**: Extracted data about people.
- **Line**: 131
- **Reference**: [libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py:131](../libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models_docs.md)
- **Methods**: 

#### `Joke`

- **Type**: class
- **Description**: Joke to tell user.
- **Line**: 65
- **Reference**: [libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py:65](../libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models_docs.md)
- **Methods**: 

#### `JokeSchema`

- **Type**: class
- **Description**: Joke to tell user.
- **Line**: 98
- **Reference**: [libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py:98](../libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models_docs.md)
- **Methods**: 

#### `Person`

- **Type**: class
- **Description**: Information about a person.
- **Line**: 120
- **Reference**: [libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py:120](../libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models_docs.md)
- **Methods**: 

### Functions

#### `get_current_weather`

- **Type**: function
- **Description**: Gets the current weather in a given location.
- **Line**: 25
- **Reference**: [libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py:25](../libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models_docs.md)
- **Arguments**: `location`

#### `get_weather`

- **Type**: function
- **Description**: Get the weather for a location.
- **Line**: 250
- **Reference**: [libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py:250](../libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models_docs.md)
- **Arguments**: `location`

#### `test_agent_loop`

- **Type**: function
- **Description**: Test agent loop with tool calling and message passing.
- **Line**: 246
- **Reference**: [libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py:246](../libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models_docs.md)
- **Arguments**: `model`, `output_version`

#### `test_init_connection_error`

- **Type**: function
- **Description**: Test that a `ValidationError` is raised on connect failure during init.
- **Line**: 42
- **Reference**: [libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py:42](../libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models_docs.md)
- **Arguments**: `mock_list`

#### `test_init_model_not_found`

- **Type**: function
- **Description**: Test that a ValueError is raised when the model is not found.
- **Line**: 33
- **Reference**: [libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py:33](../libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models_docs.md)
- **Arguments**: `mock_list`

#### `test_init_response_error`

- **Type**: function
- **Description**: Test that a ResponseError is raised.
- **Line**: 52
- **Reference**: [libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py:52](../libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models_docs.md)
- **Arguments**: `mock_list`

#### `test_structured_output`

- **Type**: function
- **Description**: Test to verify structured output via tool calling and `format` parameter.
- **Line**: 62
- **Reference**: [libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py:62](../libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models_docs.md)
- **Arguments**: `method`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `httpx.ConnectError`

- **Type**: import
- **Description**: Imported module or function: httpx.ConnectError

#### `langchain_core.messages.ai.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ai.AIMessage

#### `langchain_core.messages.ai.AIMessageChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ai.AIMessageChunk

#### `langchain_core.messages.human.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.human.HumanMessage

#### `langchain_core.messages.tool.ToolCallChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.tool.ToolCallChunk

#### `langchain_core.messages.tool.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.tool.ToolMessage

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `langchain_ollama.ChatOllama`

- **Type**: import
- **Description**: Imported module or function: langchain_ollama.ChatOllama

#### `ollama.ResponseError`

- **Type**: import
- **Description**: Imported module or function: ollama.ResponseError

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.ValidationError`

- **Type**: import
- **Description**: Imported module or function: pydantic.ValidationError

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Alan`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Boston`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `ChatOllama`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `ConnectError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Explain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Extracted`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Flags`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Francisco`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Gets`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Height`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Information`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `MagicMock`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Ollama`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `ResponseError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Schema`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Smith`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Stream`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Tell`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `ToolCallChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `Typed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `ValidationError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `across`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/ollama/tests/integration_tests/chat_models/test_chat_models.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
