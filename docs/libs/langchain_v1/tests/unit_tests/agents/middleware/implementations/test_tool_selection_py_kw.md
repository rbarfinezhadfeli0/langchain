# Keywords: libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py`.

---

### Classs

#### `FakeModel`

- **Type**: class
- **Description**: Class definition: FakeModel
- **Line**: 52
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:52](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Methods**: `bind_tools`

#### `TestAlwaysInclude`

- **Type**: class
- **Description**: Test always_include functionality.
- **Line**: 328
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:328](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Methods**: `test_always_include_tools_present`, `test_always_include_not_counted_against_max`, `test_multiple_always_include_tools`

#### `TestDuplicateAndInvalidTools`

- **Type**: class
- **Description**: Test handling of duplicate and invalid tool selections.
- **Line**: 489
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:489](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Methods**: `test_duplicate_tool_selection_deduplicated`, `test_max_tools_with_duplicates`

#### `TestEdgeCases`

- **Type**: class
- **Description**: Test edge cases and error handling.
- **Line**: 601
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:601](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Methods**: `test_empty_tools_list_raises_error`

#### `TestLLMToolSelectorBasic`

- **Type**: class
- **Description**: Test basic tool selection functionality.
- **Line**: 93
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:93](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Methods**: `test_sync_basic_selection`

#### `TestMaxToolsLimiting`

- **Type**: class
- **Description**: Test max_tools limiting behavior.
- **Line**: 211
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:211](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Methods**: `test_max_tools_limits_selection`, `test_no_max_tools_uses_all_selected`

### Functions

#### `bind_tools`

- **Type**: function
- **Description**: Function: bind_tools
- **Line**: 55
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:55](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Arguments**: `self`, `tools`

#### `calculate`

- **Type**: function
- **Description**: Perform mathematical calculations.
- **Line**: 35
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:35](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Arguments**: `expression`

#### `get_stock_price`

- **Type**: function
- **Description**: Get current stock price for a symbol.
- **Line**: 47
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:47](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Arguments**: `symbol`

#### `get_weather`

- **Type**: function
- **Description**: Get current weather for a location.
- **Line**: 23
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:23](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Arguments**: `location`

#### `search_web`

- **Type**: function
- **Description**: Search the web for information.
- **Line**: 29
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:29](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Arguments**: `query`

#### `send_email`

- **Type**: function
- **Description**: Send an email to someone.
- **Line**: 41
- **Reference**: [libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py:41](../libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection_docs.md)
- **Arguments**: `to`, `subject`

### Imports

#### `itertools.cycle`

- **Type**: import
- **Description**: Imported module or function: itertools.cycle

#### `langchain.agents.create_agent`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.create_agent

#### `langchain.agents.middleware.LLMToolSelectorMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.LLMToolSelectorMiddleware

#### `langchain.agents.middleware.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.ModelRequest

#### `langchain.agents.middleware.tool_selection._create_tool_selection_response`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.tool_selection._create_tool_selection_response

#### `langchain.agents.middleware.types.AgentState`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentState

#### `langchain.agents.middleware.wrap_model_call`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.wrap_model_call

#### `langchain.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain.messages.AIMessage

#### `langchain_core.language_models.LanguageModelInput`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.LanguageModelInput

#### `langchain_core.language_models.fake_chat_models.GenericFakeChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.fake_chat_models.GenericFakeChatModel

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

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

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `AssertionError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Done`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Duplicates`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Email`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `FakeToolCallingModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `LLMToolSelectorMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `LanguageModelInput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Middleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Must`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `NOTE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Paris`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Perform`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Second`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Select`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Selector`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Send`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Stock`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `ToolSelectionResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Union`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Unit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Verify`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `Weather`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `What`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `_create_tool_selection_response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `against`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/tests/unit_tests/agents/middleware/implementations/test_tool_selection.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
