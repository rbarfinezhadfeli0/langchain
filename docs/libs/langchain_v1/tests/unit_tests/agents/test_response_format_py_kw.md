# Keywords: libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/test_response_format.py`.

---

### Classs

#### `CustomModel`

- **Type**: class
- **Description**: Class definition: CustomModel
- **Line**: 757
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:757](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Methods**: `bind_tools`

#### `LocationResponse`

- **Type**: class
- **Description**: Class definition: LocationResponse
- **Line**: 65
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:65](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Methods**: 

#### `LocationTypedDict`

- **Type**: class
- **Description**: Class definition: LocationTypedDict
- **Line**: 70
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:70](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Methods**: 

#### `ModelSwappingMiddleware`

- **Type**: class
- **Description**: Class definition: ModelSwappingMiddleware
- **Line**: 780
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:780](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Methods**: `wrap_model_call`

#### `TestDynamicModelWithResponseFormat`

- **Type**: class
- **Description**: Test response_format with middleware that modifies the model.
- **Line**: 741
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:741](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Methods**: `test_middleware_model_swap_provider_to_tool_strategy`

#### `TestResponseFormatAsModel`

- **Type**: class
- **Description**: Class definition: TestResponseFormatAsModel
- **Line**: 112
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:112](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Methods**: `test_pydantic_model`, `test_dataclass`, `test_typed_dict`, `test_json_schema`

#### `TestResponseFormatAsProviderStrategy`

- **Type**: class
- **Description**: Class definition: TestResponseFormatAsProviderStrategy
- **Line**: 643
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:643](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Methods**: `test_pydantic_model`, `test_validation_error_with_invalid_response`, `test_dataclass`, `test_typed_dict`, `test_json_schema`

#### `TestResponseFormatAsToolStrategy`

- **Type**: class
- **Description**: Class definition: TestResponseFormatAsToolStrategy
- **Line**: 198
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:198](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Methods**: `test_pydantic_model`, `test_dataclass`, `test_typed_dict`, `test_json_schema`, `test_union_of_json_schemas`, `test_union_of_types`, `test_multiple_structured_outputs_error_without_retry`, `test_multiple_structured_outputs_with_retry`, `test_structured_output_parsing_error_without_retry`, `test_structured_output_parsing_error_with_retry`

#### `WeatherBaseModel`

- **Type**: class
- **Description**: Weather response.
- **Line**: 32
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:32](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Methods**: 

#### `WeatherDataclass`

- **Type**: class
- **Description**: Weather response.
- **Line**: 40
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:40](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Methods**: 

#### `WeatherTypedDict`

- **Type**: class
- **Description**: Weather response.
- **Line**: 47
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:47](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Methods**: 

### Functions

#### `bind_tools`

- **Type**: function
- **Description**: Function: bind_tools
- **Line**: 760
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:760](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Arguments**: `self`, `tools`

#### `custom_message`

- **Type**: function
- **Description**: Function: custom_message
- **Line**: 552
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:552](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Arguments**: `exception`

#### `get_location`

- **Type**: function
- **Description**: Get the current location.
- **Line**: 94
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:94](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Arguments**: 

#### `get_weather`

- **Type**: function
- **Description**: Get the weather.
- **Line**: 87
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:87](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Arguments**: 

#### `mock_supports_provider_strategy`

- **Type**: function
- **Description**: Track which model is checked and return True for ProviderStrategy.
- **Line**: 793
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/test_response_format.py:793](../libs/langchain_v1/tests/unit_tests/agents/test_response_format_docs.md)
- **Arguments**: `model`, `tools`

### Imports

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `dataclasses.dataclass`

- **Type**: import
- **Description**: Imported module or function: dataclasses.dataclass

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain.agents.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.create_agent

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.structured_output.MultipleStructuredOutputsError`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.structured_output.MultipleStructuredOutputsError

#### `langchain.agents.structured_output.ProviderStrategy`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.structured_output.ProviderStrategy

#### `langchain.agents.structured_output.StructuredOutputValidationError`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.structured_output.StructuredOutputValidationError

#### `langchain.agents.structured_output.ToolStrategy`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.structured_output.ToolStrategy

#### `langchain.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain.messages.AIMessage

#### `langchain.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain.tools.BaseTool

#### `langchain.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain.tools.tool

#### `langchain_core.language_models.LanguageModelInput`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LanguageModelInput

#### `langchain_core.language_models.fake_chat_models.GenericFakeChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.fake_chat_models.GenericFakeChatModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `CoreAIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Disable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Give`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `LanguageModelInput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Multiple`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `MultipleStructuredOutputsError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `ProviderStrategy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Record`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Replace`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Simulate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Standardized`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `StructuredOutputParsingError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `StructuredOutputValidationError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Temperature`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `ToolStrategy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Track`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Union`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Verifies`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Weather`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py

#### `Where`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/test_response_format.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
