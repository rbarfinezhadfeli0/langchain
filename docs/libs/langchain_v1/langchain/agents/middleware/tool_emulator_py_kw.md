# Keywords: libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/tool_emulator.py`.

---

### Classs

#### `LLMToolEmulator`

- **Type**: class
- **Description**: Emulates specified tools using an LLM instead of executing them.

This middleware allows selective emulation of tools for testing purposes.

By default (when `tools=None`), all tools are emulated. You
- **Line**: 22
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_emulator.py:22](../libs/langchain_v1/langchain/agents/middleware/tool_emulator_docs.md)
- **Methods**: `__init__`, `wrap_tool_call`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the tool emulator.

Args:
    tools: List of tool names (`str`) or `BaseTool` instances to emulate.

        If `None`, ALL tools will be emulated.

        If empty list, no tools will be 
- **Line**: 58
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_emulator.py:58](../libs/langchain_v1/langchain/agents/middleware/tool_emulator_docs.md)
- **Arguments**: `self`

#### `wrap_tool_call`

- **Type**: function
- **Description**: Emulate tool execution using LLM if tool should be emulated.

Args:
    request: Tool call request to potentially emulate.
    handler: Callback to execute the tool (can be called multiple times).

Re
- **Line**: 101
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/tool_emulator.py:101](../libs/langchain_v1/langchain/agents/middleware/tool_emulator_docs.md)
- **Arguments**: `self`, `request`, `handler`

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

#### `langchain.agents.middleware.types.AgentMiddleware`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.AgentMiddleware

#### `langchain.agents.middleware.types.ToolCallRequest`

- **Type**: import
- **Description**: Imported module or function: langchain.agents.middleware.types.ToolCallRequest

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

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langgraph.types.Command`

- **Type**: import
- **Description**: Imported module or function: langgraph.types.Command

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Assume`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Command`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Emulate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Emulates`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Introduce`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `ONLY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Short`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `ToolCallRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `allows`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `attribute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `awrap_tool_call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py

#### `behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/tool_emulator.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
