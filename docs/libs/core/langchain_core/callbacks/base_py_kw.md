# Keywords: libs/core/langchain_core/callbacks/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/callbacks/base.py`.

---

### Classs

#### `AsyncCallbackHandler`

- **Type**: class
- **Description**: Async callback handler for LangChain.
- **Line**: 477
- **Reference**: [libs/core/langchain_core/callbacks/base.py:477](../libs/core/langchain_core/callbacks/base_docs.md)
- **Methods**: 

#### `BaseCallbackHandler`

- **Type**: class
- **Description**: Base callback handler for LangChain.
- **Line**: 425
- **Reference**: [libs/core/langchain_core/callbacks/base.py:425](../libs/core/langchain_core/callbacks/base_docs.md)
- **Methods**: `ignore_llm`, `ignore_retry`, `ignore_chain`, `ignore_agent`, `ignore_retriever`, `ignore_chat_model`, `ignore_custom_event`

#### `BaseCallbackManager`

- **Type**: class
- **Description**: Base callback manager for LangChain.
- **Line**: 885
- **Reference**: [libs/core/langchain_core/callbacks/base.py:885](../libs/core/langchain_core/callbacks/base_docs.md)
- **Methods**: `__init__`, `copy`, `merge`, `is_async`, `add_handler`, `remove_handler`, `set_handlers`, `set_handler`, `add_tags`, `remove_tags`

#### `CallbackManagerMixin`

- **Type**: class
- **Description**: Mixin for callback manager.
- **Line**: 230
- **Reference**: [libs/core/langchain_core/callbacks/base.py:230](../libs/core/langchain_core/callbacks/base_docs.md)
- **Methods**: `on_llm_start`, `on_chat_model_start`, `on_retriever_start`, `on_chain_start`, `on_tool_start`

#### `ChainManagerMixin`

- **Type**: class
- **Description**: Mixin for chain callbacks.
- **Line**: 120
- **Reference**: [libs/core/langchain_core/callbacks/base.py:120](../libs/core/langchain_core/callbacks/base_docs.md)
- **Methods**: `on_chain_end`, `on_chain_error`, `on_agent_action`, `on_agent_finish`

#### `LLMManagerMixin`

- **Type**: class
- **Description**: Mixin for LLM callbacks.
- **Line**: 61
- **Reference**: [libs/core/langchain_core/callbacks/base.py:61](../libs/core/langchain_core/callbacks/base_docs.md)
- **Methods**: `on_llm_new_token`, `on_llm_end`, `on_llm_error`

#### `RetrieverManagerMixin`

- **Type**: class
- **Description**: Mixin for Retriever callbacks.
- **Line**: 23
- **Reference**: [libs/core/langchain_core/callbacks/base.py:23](../libs/core/langchain_core/callbacks/base_docs.md)
- **Methods**: `on_retriever_error`, `on_retriever_end`

#### `RunManagerMixin`

- **Type**: class
- **Description**: Mixin for run manager.
- **Line**: 364
- **Reference**: [libs/core/langchain_core/callbacks/base.py:364](../libs/core/langchain_core/callbacks/base_docs.md)
- **Methods**: `on_text`, `on_retry`, `on_custom_event`

#### `ToolManagerMixin`

- **Type**: class
- **Description**: Mixin for tool callbacks.
- **Line**: 192
- **Reference**: [libs/core/langchain_core/callbacks/base.py:192](../libs/core/langchain_core/callbacks/base_docs.md)
- **Methods**: `on_tool_end`, `on_tool_error`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize callback manager.

Args:
    handlers: The handlers.
    inheritable_handlers: The inheritable handlers.
    parent_run_id: The parent run ID.
    tags: The tags.
    inheritable_tags: The 
- **Line**: 888
- **Reference**: [libs/core/langchain_core/callbacks/base.py:888](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `handlers`, `inheritable_handlers`, `parent_run_id`

#### `add_handler`

- **Type**: function
- **Description**: Add a handler to the callback manager.

Args:
    handler: The handler to add.
    inherit: Whether to inherit the handler.
- **Line**: 990
- **Reference**: [libs/core/langchain_core/callbacks/base.py:990](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `handler`, `inherit`

#### `add_metadata`

- **Type**: function
- **Description**: Add metadata to the callback manager.

Args:
    metadata: The metadata to add.
    inherit: Whether to inherit the metadata.
- **Line**: 1076
- **Reference**: [libs/core/langchain_core/callbacks/base.py:1076](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `metadata`, `inherit`

#### `add_tags`

- **Type**: function
- **Description**: Add tags to the callback manager.

Args:
    tags: The tags to add.
    inherit: Whether to inherit the tags.
- **Line**: 1046
- **Reference**: [libs/core/langchain_core/callbacks/base.py:1046](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `tags`, `inherit`

#### `copy`

- **Type**: function
- **Description**: Return a copy of the callback manager.
- **Line**: 920
- **Reference**: [libs/core/langchain_core/callbacks/base.py:920](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`

#### `ignore_agent`

- **Type**: function
- **Description**: Whether to ignore agent callbacks.
- **Line**: 457
- **Reference**: [libs/core/langchain_core/callbacks/base.py:457](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`

#### `ignore_chain`

- **Type**: function
- **Description**: Whether to ignore chain callbacks.
- **Line**: 452
- **Reference**: [libs/core/langchain_core/callbacks/base.py:452](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`

#### `ignore_chat_model`

- **Type**: function
- **Description**: Whether to ignore chat model callbacks.
- **Line**: 467
- **Reference**: [libs/core/langchain_core/callbacks/base.py:467](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`

#### `ignore_custom_event`

- **Type**: function
- **Description**: Ignore custom event.
- **Line**: 472
- **Reference**: [libs/core/langchain_core/callbacks/base.py:472](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`

#### `ignore_llm`

- **Type**: function
- **Description**: Whether to ignore LLM callbacks.
- **Line**: 442
- **Reference**: [libs/core/langchain_core/callbacks/base.py:442](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`

#### `ignore_retriever`

- **Type**: function
- **Description**: Whether to ignore retriever callbacks.
- **Line**: 462
- **Reference**: [libs/core/langchain_core/callbacks/base.py:462](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`

#### `ignore_retry`

- **Type**: function
- **Description**: Whether to ignore retry callbacks.
- **Line**: 447
- **Reference**: [libs/core/langchain_core/callbacks/base.py:447](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`

#### `is_async`

- **Type**: function
- **Description**: Whether the callback manager is async.
- **Line**: 986
- **Reference**: [libs/core/langchain_core/callbacks/base.py:986](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`

#### `merge`

- **Type**: function
- **Description**: Merge the callback manager with another callback manager.

May be overwritten in subclasses. Primarily used internally
within merge_configs.

Returns:
    The merged callback manager of the same type 
- **Line**: 932
- **Reference**: [libs/core/langchain_core/callbacks/base.py:932](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `other`

#### `on_agent_action`

- **Type**: function
- **Description**: Run on agent action.

Args:
    action: The agent action.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the parent run.
    **kwarg
- **Line**: 157
- **Reference**: [libs/core/langchain_core/callbacks/base.py:157](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `action`

#### `on_agent_finish`

- **Type**: function
- **Description**: Run on the agent end.

Args:
    finish: The agent finish.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the parent run.
    **kwar
- **Line**: 174
- **Reference**: [libs/core/langchain_core/callbacks/base.py:174](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `finish`

#### `on_chain_end`

- **Type**: function
- **Description**: Run when chain ends running.

Args:
    outputs: The outputs of the chain.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the parent
- **Line**: 123
- **Reference**: [libs/core/langchain_core/callbacks/base.py:123](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `outputs`

#### `on_chain_error`

- **Type**: function
- **Description**: Run when chain errors.

Args:
    error: The error that occurred.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the parent run.
   
- **Line**: 140
- **Reference**: [libs/core/langchain_core/callbacks/base.py:140](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `error`

#### `on_chain_start`

- **Type**: function
- **Description**: Run when a chain starts running.

Args:
    serialized: The serialized chain.
    inputs: The inputs.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. T
- **Line**: 315
- **Reference**: [libs/core/langchain_core/callbacks/base.py:315](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `serialized`, `inputs`

#### `on_chat_model_start`

- **Type**: function
- **Description**: Run when a chat model starts running.

!!! warning
    This method is called for chat models. If you're implementing a handler for
    a non-chat model, you should use `on_llm_start` instead.

Args:
 
- **Line**: 261
- **Reference**: [libs/core/langchain_core/callbacks/base.py:261](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `serialized`, `messages`

#### `on_custom_event`

- **Type**: function
- **Description**: Override to define a handler for a custom event.

Args:
    name: The name of the custom event.
    data: The data for the custom event. Format will match
        the format specified by the user.
   
- **Line**: 401
- **Reference**: [libs/core/langchain_core/callbacks/base.py:401](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `name`, `data`

#### `on_llm_end`

- **Type**: function
- **Description**: Run when LLM ends running.

Args:
    response: The response which was generated.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the
- **Line**: 85
- **Reference**: [libs/core/langchain_core/callbacks/base.py:85](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `response`

#### `on_llm_error`

- **Type**: function
- **Description**: Run when LLM errors.

Args:
    error: The error that occurred.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the parent run.
    *
- **Line**: 102
- **Reference**: [libs/core/langchain_core/callbacks/base.py:102](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `error`

#### `on_llm_new_token`

- **Type**: function
- **Description**: Run on new output token. Only available when streaming is enabled.

For both chat models and non-chat models (legacy LLMs).

Args:
    token: The new token.
    chunk: The new generated chunk, contain
- **Line**: 64
- **Reference**: [libs/core/langchain_core/callbacks/base.py:64](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `token`

#### `on_llm_start`

- **Type**: function
- **Description**: Run when LLM starts running.

!!! warning
    This method is called for non-chat models (regular LLMs). If you're
    implementing a handler for a chat model, you should use
    `on_chat_model_start` 
- **Line**: 233
- **Reference**: [libs/core/langchain_core/callbacks/base.py:233](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `serialized`, `prompts`

#### `on_retriever_end`

- **Type**: function
- **Description**: Run when Retriever ends running.

Args:
    documents: The documents retrieved.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the p
- **Line**: 43
- **Reference**: [libs/core/langchain_core/callbacks/base.py:43](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `documents`

#### `on_retriever_error`

- **Type**: function
- **Description**: Run when Retriever errors.

Args:
    error: The error that occurred.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the parent run.
- **Line**: 26
- **Reference**: [libs/core/langchain_core/callbacks/base.py:26](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `error`

#### `on_retriever_start`

- **Type**: function
- **Description**: Run when the Retriever starts running.

Args:
    serialized: The serialized Retriever.
    query: The query.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent r
- **Line**: 292
- **Reference**: [libs/core/langchain_core/callbacks/base.py:292](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `serialized`, `query`

#### `on_retry`

- **Type**: function
- **Description**: Run on a retry event.

Args:
    retry_state: The retry state.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the parent run.
    **
- **Line**: 384
- **Reference**: [libs/core/langchain_core/callbacks/base.py:384](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `retry_state`

#### `on_text`

- **Type**: function
- **Description**: Run on an arbitrary text.

Args:
    text: The text.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the parent run.
    **kwargs: Ad
- **Line**: 367
- **Reference**: [libs/core/langchain_core/callbacks/base.py:367](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `text`

#### `on_tool_end`

- **Type**: function
- **Description**: Run when the tool ends running.

Args:
    output: The output of the tool.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the parent
- **Line**: 195
- **Reference**: [libs/core/langchain_core/callbacks/base.py:195](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `output`

#### `on_tool_error`

- **Type**: function
- **Description**: Run when tool errors.

Args:
    error: The error that occurred.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent run ID. This is the ID of the parent run.
    
- **Line**: 212
- **Reference**: [libs/core/langchain_core/callbacks/base.py:212](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `error`

#### `on_tool_start`

- **Type**: function
- **Description**: Run when the tool starts running.

Args:
    serialized: The serialized chain.
    input_str: The input string.
    run_id: The run ID. This is the ID of the current run.
    parent_run_id: The parent
- **Line**: 338
- **Reference**: [libs/core/langchain_core/callbacks/base.py:338](../libs/core/langchain_core/callbacks/base_docs.md)
- **Arguments**: `self`, `serialized`, `input_str`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.outputs.ChatGenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGenerationChunk

#### `langchain_core.outputs.GenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.GenerationChunk

#### `langchain_core.outputs.LLMResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.LLMResult

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Group`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Merge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Merging`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Mixin`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Primarily`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `RetryCallState`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `StdOutCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `StreamingStdOutCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `__class__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/callbacks/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
