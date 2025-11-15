# Keywords: libs/langchain_v1/langchain/agents/middleware/context_editing.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/context_editing.py`.

---

### Classs

#### `ClearToolUsesEdit`

- **Type**: class
- **Description**: Configuration for clearing tool outputs when token limits are exceeded.
- **Line**: 56
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/context_editing.py:56](../libs/langchain_v1/langchain/agents/middleware/context_editing_docs.md)
- **Methods**: `apply`, `_build_cleared_tool_input_message`

#### `ContextEdit`

- **Type**: class
- **Description**: Protocol describing a context editing strategy.
- **Line**: 42
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/context_editing.py:42](../libs/langchain_v1/langchain/agents/middleware/context_editing_docs.md)
- **Methods**: `apply`

#### `ContextEditingMiddleware`

- **Type**: class
- **Description**: Automatically prune tool results to manage context size.

The middleware applies a sequence of edits when the total input token count exceeds
configured thresholds.

Currently the `ClearToolUsesEdit` 
- **Line**: 185
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/context_editing.py:185](../libs/langchain_v1/langchain/agents/middleware/context_editing_docs.md)
- **Methods**: `__init__`, `wrap_model_call`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize an instance of context editing middleware.

Args:
    edits: Sequence of edit strategies to apply.

        Defaults to a single `ClearToolUsesEdit` mirroring Anthropic defaults.
    token_
- **Line**: 198
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/context_editing.py:198](../libs/langchain_v1/langchain/agents/middleware/context_editing_docs.md)
- **Arguments**: `self`

#### `_build_cleared_tool_input_message`

- **Type**: function
- **Description**: Function: _build_cleared_tool_input_message
- **Line**: 155
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/context_editing.py:155](../libs/langchain_v1/langchain/agents/middleware/context_editing_docs.md)
- **Arguments**: `self`, `message`, `tool_call_id`

#### `apply`

- **Type**: function
- **Description**: Apply the clear-tool-uses strategy.
- **Line**: 77
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/context_editing.py:77](../libs/langchain_v1/langchain/agents/middleware/context_editing_docs.md)
- **Arguments**: `self`, `messages`

#### `count_tokens`

- **Type**: function
- **Description**: Function: count_tokens
- **Line**: 264
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/context_editing.py:264](../libs/langchain_v1/langchain/agents/middleware/context_editing_docs.md)
- **Arguments**: `messages`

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

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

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

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.AnyMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AnyMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.SystemMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.SystemMessage

#### `langchain_core.messages.ToolMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ToolMessage

#### `langchain_core.messages.utils.count_tokens_approximately`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.utils.count_tokens_approximately

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Apply`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Automatically`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Awaitable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Configuration`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Currently`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Minimum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Mirrors`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `ModelCallResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `ModelRequest`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `ModelResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Placeholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Protocol`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `S105`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `S107`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Token`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `TokenCounter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `__all__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `accurate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `agnostic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `ai_message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `aligning`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `applies`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `approximate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/context_editing.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
