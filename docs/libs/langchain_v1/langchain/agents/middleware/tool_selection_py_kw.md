# Keywords: libs/langchain_v1/langchain/agents/middleware/tool_selection.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/tool_selection.py`.

---

### Classs

#### `LLMToolSelectorMiddleware`

- **Type**: class
- **Description**: Uses an LLM to select relevant tools before calling the main model.

When an agent has many tools available, this middleware filters them down
to only the most relevant ones for the user's query. This
- **Line**: 88
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_selection.py:88](../libs/langchain_v1/langchain/agents/middleware/tool_selection_docs.md)
- **Methods**: `__init__`, `_prepare_selection_request`, `_process_selection_response`, `wrap_model_call`

#### `ToolSelectionResponse`

- **Type**: class
- **Description**: Use to select relevant tools.
- **Line**: 68
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_selection.py:68](../libs/langchain_v1/langchain/agents/middleware/tool_selection_docs.md)
- **Methods**: 

#### `_SelectionRequest`

- **Type**: class
- **Description**: Prepared inputs for tool selection.
- **Line**: 35
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_selection.py:35](../libs/langchain_v1/langchain/agents/middleware/tool_selection_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the tool selector.

Args:
    model: Model to use for selection.

        If not provided, uses the agent's main model.

        Can be a model identifier string or `BaseChatModel` instance
- **Line**: 113
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_selection.py:113](../libs/langchain_v1/langchain/agents/middleware/tool_selection_docs.md)
- **Arguments**: `self`

#### `_create_tool_selection_response`

- **Type**: function
- **Description**: Create a structured output schema for tool selection.

Args:
    tools: Available tools to include in the schema.

Returns:
    `TypeAdapter` for a schema where each tool name is a `Literal` with its

- **Line**: 45
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_selection.py:45](../libs/langchain_v1/langchain/agents/middleware/tool_selection_docs.md)
- **Arguments**: `tools`

#### `_prepare_selection_request`

- **Type**: function
- **Description**: Prepare inputs for tool selection.

Returns:
    `SelectionRequest` with prepared inputs, or `None` if no selection is
        needed.
- **Line**: 149
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_selection.py:149](../libs/langchain_v1/langchain/agents/middleware/tool_selection_docs.md)
- **Arguments**: `self`, `request`

#### `_process_selection_response`

- **Type**: function
- **Description**: Process the selection response and return filtered `ModelRequest`.
- **Line**: 214
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_selection.py:214](../libs/langchain_v1/langchain/agents/middleware/tool_selection_docs.md)
- **Arguments**: `self`, `response`, `available_tools`, `valid_tool_names`, `request`

#### `_render_tool_list`

- **Type**: function
- **Description**: Format tools as markdown list.

Args:
    tools: Tools to format.

Returns:
    Markdown string with each tool on a new line.
- **Line**: 76
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_selection.py:76](../libs/langchain_v1/langchain/agents/middleware/tool_selection_docs.md)
- **Arguments**: `tools`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Awaitable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Awaitable

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `dataclasses.dataclass`

- **Type**: import
- **Description**: Imported module or function: dataclasses.dataclass

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.ModelCallResult`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelCallResult

#### `langchain.agents.middleware.types.ModelRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelRequest

#### `langchain.agents.middleware.types.ModelResponse`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ModelResponse

#### `langchain.chat_models.base.init_chat_model`

- **Type**: import
- **Description**: Imported module or function: langchain.chat_models.base.init_chat_model

#### `langchain.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain.tools.BaseTool

#### `langchain_core.language_models.chat_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.chat_models.BaseChatModel

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.TypeAdapter`

- **Type**: import
- **Description**: Imported module or function: pydantic.TypeAdapter

### Identifiers

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Annotated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `AssertionError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Available`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `ERA001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Instructions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Limit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Markdown`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `ModelCallResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Place`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Prepare`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Prepared`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `SelectionRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Separate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `TypeAdapter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `UP007`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py

#### `Union`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_selection.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
