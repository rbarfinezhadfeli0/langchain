# Keywords: libs/core/langchain_core/callbacks/usage.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/callbacks/usage.py`.

---

### Classs

#### `UsageMetadataCallbackHandler`

- **Type**: class
- **Description**: Callback Handler that tracks AIMessage.usage_metadata.

Example:
    ```python
    from langchain.chat_models import init_chat_model
    from langchain_core.callbacks import UsageMetadataCallbackHandl
- **Line**: 18
- **Reference**: [libs/core/langchain_core/callbacks/usage.py:18](../libs/core/langchain_core/callbacks/usage_docs.md)
- **Methods**: `__init__`, `__repr__`, `on_llm_end`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the UsageMetadataCallbackHandler.
- **Line**: 50
- **Reference**: [libs/core/langchain_core/callbacks/usage.py:50](../libs/core/langchain_core/callbacks/usage_docs.md)
- **Arguments**: `self`

#### `__repr__`

- **Type**: function
- **Description**: Function: __repr__
- **Line**: 57
- **Reference**: [libs/core/langchain_core/callbacks/usage.py:57](../libs/core/langchain_core/callbacks/usage_docs.md)
- **Arguments**: `self`

#### `get_usage_metadata_callback`

- **Type**: function
- **Description**: Get usage metadata callback.

Get context manager for tracking usage metadata across chat model calls using
`AIMessage.usage_metadata`.

Args:
    name: The name of the context variable.

Yields:
    
- **Line**: 92
- **Reference**: [libs/core/langchain_core/callbacks/usage.py:92](../libs/core/langchain_core/callbacks/usage_docs.md)
- **Arguments**: `name`

#### `on_llm_end`

- **Type**: function
- **Description**: Collect token usage.
- **Line**: 61
- **Reference**: [libs/core/langchain_core/callbacks/usage.py:61](../libs/core/langchain_core/callbacks/usage_docs.md)
- **Arguments**: `self`, `response`

### Imports

#### `collections.abc.Generator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Generator

#### `contextlib.contextmanager`

- **Type**: import
- **Description**: Imported module or function: contextlib.contextmanager

#### `contextvars.ContextVar`

- **Type**: import
- **Description**: Imported module or function: contextvars.ContextVar

#### `langchain_core.callbacks.BaseCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.BaseCallbackHandler

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.ai.UsageMetadata`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ai.UsageMetadata

#### `langchain_core.messages.ai.add_usage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.ai.add_usage

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `langchain_core.tracers.context.register_configure_hook`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.context.register_configure_hook

#### `threading`

- **Type**: import
- **Description**: Imported module or function: threading

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Collect`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `ContextVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Generator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Handler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `IndexError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Lock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `UsageMetadata`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `Yields`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `_lock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `across`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `add_usage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `added`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `anthropic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `audio`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `behind`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `cache_creation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `cache_read`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `calls`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `chat_models`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `claude`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `config`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `context`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `contextlib`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `contextmanager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `contextvars`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/usage.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
