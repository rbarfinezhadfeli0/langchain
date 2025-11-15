# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py`.

---

### Classs

#### `FakeEmulatorModel`

- **Type**: class
- **Description**: Fake model for emulating tool responses.
- **Line**: 83
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:83](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `FakeModel`

- **Type**: class
- **Description**: Fake model that supports bind_tools.
- **Line**: 40
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:40](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Methods**: `bind_tools`

#### `TestLLMToolEmulatorAsync`

- **Type**: class
- **Description**: Test async tool emulator functionality.
- **Line**: 423
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:423](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Methods**: 

#### `TestLLMToolEmulatorBasic`

- **Type**: class
- **Description**: Test basic tool emulator functionality.
- **Line**: 120
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:120](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Methods**: `test_emulates_specified_tool_by_name`, `test_emulates_specified_tool_by_instance`, `test_non_emulated_tools_execute_normally`, `test_empty_tools_to_emulate_does_nothing`, `test_none_tools_emulates_all`

#### `TestLLMToolEmulatorModelConfiguration`

- **Type**: class
- **Description**: Test custom model configuration for emulation.
- **Line**: 365
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:365](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Methods**: `test_custom_model_string`, `test_custom_model_instance`, `test_default_model_used_when_none`

#### `TestLLMToolEmulatorMultipleTools`

- **Type**: class
- **Description**: Test emulating multiple tools.
- **Line**: 289
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:289](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Methods**: `test_emulate_multiple_tools`, `test_mixed_emulated_and_real_tools`

### Functions

#### `_generate`

- **Type**: function
- **Description**: Function: _generate
- **Line**: 89
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:89](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 116
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:116](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Arguments**: `self`

#### `bind_tools`

- **Type**: function
- **Description**: Function: bind_tools
- **Line**: 45
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:45](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Arguments**: `self`, `tools`

#### `calculator`

- **Type**: function
- **Description**: Perform mathematical calculations.
- **Line**: 34
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:34](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Arguments**: `expression`

#### `get_weather`

- **Type**: function
- **Description**: Get current weather for a location.
- **Line**: 22
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:22](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Arguments**: `location`

#### `search_web`

- **Type**: function
- **Description**: Search the web for information.
- **Line**: 28
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py:28](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator_docs.md)
- **Arguments**: `query`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `itertools.cycle`

- **Type**: import
- **Description**: Imported module or function: itertools.cycle

#### `langchain.agents.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.create_agent

#### `langchain.agents.middleware.LLMToolEmulator`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.LLMToolEmulator

#### `langchain.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain.messages.AIMessage

#### `langchain_core.language_models.LanguageModelInput`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LanguageModelInput

#### `langchain_core.language_models.chat_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.chat_models.BaseChatModel

#### `langchain_core.language_models.fake_chat_models.GenericFakeChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.fake_chat_models.GenericFakeChatModel

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.ChatResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatResult

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_core.tools.tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.tool

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Calculate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Calculator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Done`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Emulated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Just`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `LLMToolEmulator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `LanguageModelInput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `NOTE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Paris`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Perform`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Union`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Unit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `Weather`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `_agenerate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `actual`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `agent_model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_emulator.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
