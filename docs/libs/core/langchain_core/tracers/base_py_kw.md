# Keywords: libs/core/langchain_core/tracers/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tracers/base.py`.

---

### Classs

#### `AsyncBaseTracer`

- **Type**: class
- **Description**: Async Base interface for tracers.
- **Line**: 529
- **Reference**: [libs/core/langchain_core/tracers/base.py:529](../libs/core/langchain_core/tracers/base_docs.md)
- **Methods**: 

#### `BaseTracer`

- **Type**: class
- **Description**: Base interface for tracers.
- **Line**: 33
- **Reference**: [libs/core/langchain_core/tracers/base.py:33](../libs/core/langchain_core/tracers/base_docs.md)
- **Methods**: `_persist_run`, `_start_trace`, `_end_trace`, `on_chat_model_start`, `on_llm_start`, `on_llm_new_token`, `on_retry`, `on_llm_end`, `on_llm_error`, `on_chain_start`

### Functions

#### `__copy__`

- **Type**: function
- **Description**: Return self.
- **Line**: 524
- **Reference**: [libs/core/langchain_core/tracers/base.py:524](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`

#### `__deepcopy__`

- **Type**: function
- **Description**: Return self.
- **Line**: 520
- **Reference**: [libs/core/langchain_core/tracers/base.py:520](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `memo`

#### `_end_trace`

- **Type**: function
- **Description**: End a trace for a run.
- **Line**: 45
- **Reference**: [libs/core/langchain_core/tracers/base.py:45](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `run`

#### `_persist_run`

- **Type**: function
- **Description**: Persist a run.
- **Line**: 37
- **Reference**: [libs/core/langchain_core/tracers/base.py:37](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `run`

#### `_start_trace`

- **Type**: function
- **Description**: Start a trace for a run.
- **Line**: 40
- **Reference**: [libs/core/langchain_core/tracers/base.py:40](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `run`

#### `on_chain_end`

- **Type**: function
- **Description**: End a trace for a chain run.

Args:
    outputs: The outputs for the chain.
    run_id: The run ID.
    inputs: The inputs for the chain.
    **kwargs: Additional arguments.

Returns:
    The run.
- **Line**: 284
- **Reference**: [libs/core/langchain_core/tracers/base.py:284](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `outputs`

#### `on_chain_error`

- **Type**: function
- **Description**: Handle an error for a chain run.

Args:
    error: The error.
    inputs: The inputs for the chain.
    run_id: The run ID.
    **kwargs: Additional arguments.

Returns:
    The run.
- **Line**: 313
- **Reference**: [libs/core/langchain_core/tracers/base.py:313](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `error`

#### `on_chain_start`

- **Type**: function
- **Description**: Start a trace for a chain run.

Args:
    serialized: The serialized chain.
    inputs: The inputs for the chain.
    run_id: The run ID.
    tags: The tags for the run.
    parent_run_id: The parent 
- **Line**: 239
- **Reference**: [libs/core/langchain_core/tracers/base.py:239](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `serialized`, `inputs`

#### `on_chat_model_start`

- **Type**: function
- **Description**: Start a trace for an LLM run.

Args:
    serialized: The serialized model.
    messages: The messages to start the chat with.
    run_id: The run ID.
    tags: The tags for the run.
    parent_run_id:
- **Line**: 52
- **Reference**: [libs/core/langchain_core/tracers/base.py:52](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `serialized`, `messages`

#### `on_llm_end`

- **Type**: function
- **Description**: End a trace for an LLM run.

Args:
    response: The response.
    run_id: The run ID.
    **kwargs: Additional arguments.

Returns:
    The run.
- **Line**: 191
- **Reference**: [libs/core/langchain_core/tracers/base.py:191](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `response`

#### `on_llm_error`

- **Type**: function
- **Description**: Handle an error for an LLM run.

Args:
    error: The error.
    run_id: The run ID.
    **kwargs: Additional arguments.

Returns:
    The run.
- **Line**: 212
- **Reference**: [libs/core/langchain_core/tracers/base.py:212](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `error`

#### `on_llm_new_token`

- **Type**: function
- **Description**: Run on new LLM token. Only available when streaming is enabled.

Args:
    token: The token.
    chunk: The chunk.
    run_id: The run ID.
    parent_run_id: The parent run ID.
    **kwargs: Additiona
- **Line**: 135
- **Reference**: [libs/core/langchain_core/tracers/base.py:135](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `token`

#### `on_llm_start`

- **Type**: function
- **Description**: Start a trace for an LLM run.

Args:
    serialized: The serialized model.
    prompts: The prompts to start the LLM with.
    run_id: The run ID.
    tags: The tags for the run.
    parent_run_id: Th
- **Line**: 93
- **Reference**: [libs/core/langchain_core/tracers/base.py:93](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `serialized`, `prompts`

#### `on_retriever_end`

- **Type**: function
- **Description**: Run when the Retriever ends running.

Args:
    documents: The documents.
    run_id: The run ID.
    **kwargs: Additional arguments.

Returns:
    The run.
- **Line**: 499
- **Reference**: [libs/core/langchain_core/tracers/base.py:499](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `documents`

#### `on_retriever_error`

- **Type**: function
- **Description**: Run when Retriever errors.

Args:
    error: The error.
    run_id: The run ID.
    **kwargs: Additional arguments.

Returns:
    The run.
- **Line**: 473
- **Reference**: [libs/core/langchain_core/tracers/base.py:473](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `error`

#### `on_retriever_start`

- **Type**: function
- **Description**: Run when the Retriever starts running.

Args:
    serialized: The serialized retriever.
    query: The query.
    run_id: The run ID.
    parent_run_id: The parent run ID.
    tags: The tags for the r
- **Line**: 431
- **Reference**: [libs/core/langchain_core/tracers/base.py:431](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `serialized`, `query`

#### `on_retry`

- **Type**: function
- **Description**: Run on retry.

Args:
    retry_state: The retry state.
    run_id: The run ID.
    **kwargs: Additional arguments.

Returns:
    The run.
- **Line**: 168
- **Reference**: [libs/core/langchain_core/tracers/base.py:168](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `retry_state`

#### `on_tool_end`

- **Type**: function
- **Description**: End a trace for a tool run.

Args:
    output: The output for the tool.
    run_id: The run ID.
    **kwargs: Additional arguments.

Returns:
    The run.
- **Line**: 386
- **Reference**: [libs/core/langchain_core/tracers/base.py:386](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `output`

#### `on_tool_error`

- **Type**: function
- **Description**: Handle an error for a tool run.

Args:
    error: The error.
    run_id: The run ID.
    **kwargs: Additional arguments.

Returns:
    The run.
- **Line**: 406
- **Reference**: [libs/core/langchain_core/tracers/base.py:406](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `error`

#### `on_tool_start`

- **Type**: function
- **Description**: Start a trace for a tool run.

Args:
    serialized: The serialized tool.
    input_str: The input string.
    run_id: The run ID.
    tags: The tags for the run.
    parent_run_id: The parent run ID.
- **Line**: 341
- **Reference**: [libs/core/langchain_core/tracers/base.py:341](../libs/core/langchain_core/tracers/base_docs.md)
- **Arguments**: `self`, `serialized`, `input_str`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.ABC`

- **Type**: import
- **Description**: Imported module or function: abc.ABC

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.callbacks.base.AsyncCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.base.AsyncCallbackHandler

#### `langchain_core.callbacks.base.BaseCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.base.BaseCallbackHandler

#### `langchain_core.documents.Document`

- **Type**: import
- **Description**: Imported module or function: langchain_core.documents.Document

#### `langchain_core.exceptions.TracerException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.TracerException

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

#### `langchain_core.tracers.core._TracerCore`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.core._TracerCore

#### `langchain_core.tracers.schemas.Run`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.schemas.Run

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `tenacity.RetryCallState`

- **Type**: import
- **Description**: Imported module or function: tenacity.RetryCallState

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `AsyncCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Ending`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `F401`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Persist`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `RetryCallState`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Start`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Starting`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `TracerException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_complete_chain_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_complete_llm_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_complete_retrieval_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_complete_tool_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_create_chain_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_create_chat_model_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_create_llm_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_create_retrieval_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_create_tool_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_end`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_errored_chain_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_errored_llm_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_errored_retrieval_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_errored_tool_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py

#### `_llm_run_with_retry_event`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
