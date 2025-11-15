# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py`.

---

### Classs

#### `StructuredOutputRetryMiddleware`

- **Type**: class
- **Description**: Retries model calls when structured output parsing fails.
- **Line**: 21
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py:21](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry_docs.md)
- **Methods**: `__init__`, `wrap_model_call`

#### `WeatherReport`

- **Type**: class
- **Description**: Weather report schema for testing.
- **Line**: 67
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py:67](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the structured output retry middleware.

Args:
    max_retries: Maximum number of retry attempts.
- **Line**: 24
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py:24](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry_docs.md)
- **Arguments**: `self`, `max_retries`

#### `get_weather`

- **Type**: function
- **Description**: Get the weather for a given city.

Args:
    city: The city to get weather for.

Returns:
    Weather information for the city.
- **Line**: 75
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py:75](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry_docs.md)
- **Arguments**: `city`

#### `test_structured_output_retry_exceeds_max_retries`

- **Type**: function
- **Description**: Test structured output retry raises error when max retries exceeded.
- **Line**: 139
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py:139](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry_docs.md)
- **Arguments**: 

#### `test_structured_output_retry_first_attempt_invalid`

- **Type**: function
- **Description**: Test structured output retry when first two attempts have invalid output.
- **Line**: 87
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py:87](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry_docs.md)
- **Arguments**: 

#### `test_structured_output_retry_preserves_messages`

- **Type**: function
- **Description**: Test structured output retry preserves error feedback in messages.
- **Line**: 317
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py:317](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry_docs.md)
- **Arguments**: 

#### `test_structured_output_retry_succeeds_first_attempt`

- **Type**: function
- **Description**: Test structured output retry when first attempt succeeds (no retry needed).
- **Line**: 187
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py:187](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry_docs.md)
- **Arguments**: 

#### `test_structured_output_retry_validation_error`

- **Type**: function
- **Description**: Test structured output retry with schema validation errors.
- **Line**: 227
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py:227](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry_docs.md)
- **Arguments**: 

#### `test_structured_output_retry_zero_retries`

- **Type**: function
- **Description**: Test structured output retry with max_retries=0 (no retries allowed).
- **Line**: 275
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py:275](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry_docs.md)
- **Arguments**: 

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `langchain.agents.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.create_agent

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.middleware.types.ModelResponse`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelResponse

#### `langchain.agents.structured_output.StructuredOutputError`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.structured_output.StructuredOutputError

#### `langchain.agents.structured_output.ToolStrategy`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.structured_output.ToolStrategy

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `langgraph.checkpoint.memory.InMemorySaver`

- **Type**: import
- **Description**: Imported module or function: langgraph.checkpoint.memory.InMemorySaver

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tests.unit_tests.agents.model.FakeToolCallingModel`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.agents.model.FakeToolCallingModel

### Identifiers

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Berlin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `InMemorySaver`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Include`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Intercept`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `London`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Paris`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Retries`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Seattle`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Second`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `StructuredOutputError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Third`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Tokyo`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `ToolStrategy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Weather`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Would`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `Your`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `again`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `ai_content`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `ai_message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `alternation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_structured_output_retry.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
