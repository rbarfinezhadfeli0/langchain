# Keywords: libs/core/langchain_core/tracers/langchain.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tracers/langchain.py`.

---

### Classs

#### `LangChainTracer`

- **Type**: class
- **Description**: Implementation of the SharedTracer that POSTS to the LangChain endpoint.
- **Line**: 72
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:72](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Methods**: `__init__`, `_start_trace`, `on_chat_model_start`, `_persist_run`, `get_run_url`, `_get_tags`, `_persist_run_single`, `_update_run_single`, `_on_llm_start`, `_llm_run_with_token_event`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the LangChain tracer.

Args:
    example_id: The example ID.
    project_name: The project name. Defaults to the tracer project.
    client: The client. Defaults to the global client.
    t
- **Line**: 77
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:77](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `example_id`, `project_name`, `client`, `tags`

#### `_get_executor`

- **Type**: function
- **Description**: Get the executor.
- **Line**: 64
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:64](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: 

#### `_get_tags`

- **Type**: function
- **Description**: Get combined tags for a run.
- **Line**: 202
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:202](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_llm_run_with_token_event`

- **Type**: function
- **Description**: Function: _llm_run_with_token_event
- **Line**: 241
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:241](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `token`, `run_id`, `chunk`, `parent_run_id`

#### `_on_chain_end`

- **Type**: function
- **Description**: Process the Chain Run.
- **Line**: 281
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:281](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_chain_error`

- **Type**: function
- **Description**: Process the Chain Run upon error.
- **Line**: 285
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:285](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_chain_start`

- **Type**: function
- **Description**: Process the Chain Run upon start.
- **Line**: 275
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:275](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_chat_model_start`

- **Type**: function
- **Description**: Persist an LLM run.
- **Line**: 261
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:261](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_llm_end`

- **Type**: function
- **Description**: Process the LLM Run.
- **Line**: 267
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:267](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_llm_error`

- **Type**: function
- **Description**: Process the LLM Run upon error.
- **Line**: 271
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:271](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_llm_start`

- **Type**: function
- **Description**: Persist an LLM run.
- **Line**: 234
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:234](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_retriever_end`

- **Type**: function
- **Description**: Process the Retriever Run.
- **Line**: 309
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:309](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_retriever_error`

- **Type**: function
- **Description**: Process the Retriever Run upon error.
- **Line**: 313
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:313](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_retriever_start`

- **Type**: function
- **Description**: Process the Retriever Run upon start.
- **Line**: 303
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:303](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_tool_end`

- **Type**: function
- **Description**: Process the Tool Run.
- **Line**: 295
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:295](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_tool_error`

- **Type**: function
- **Description**: Process the Tool Run upon error.
- **Line**: 299
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:299](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_on_tool_start`

- **Type**: function
- **Description**: Process the Tool Run upon start.
- **Line**: 289
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:289](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_persist_run`

- **Type**: function
- **Description**: Function: _persist_run
- **Line**: 165
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:165](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_persist_run_single`

- **Type**: function
- **Description**: Persist a run.
- **Line**: 208
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:208](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_start_trace`

- **Type**: function
- **Description**: Function: _start_trace
- **Line**: 104
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:104](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `_update_run_single`

- **Type**: function
- **Description**: Update a run.
- **Line**: 223
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:223](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `run`

#### `get_client`

- **Type**: function
- **Description**: Get the client.

Returns:
    The LangSmith client.
- **Line**: 55
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:55](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: 

#### `get_run_url`

- **Type**: function
- **Description**: Get the LangSmith root run URL.

Returns:
    The LangSmith root run URL.

Raises:
    ValueError: If no traced run is found.
    ValueError: If the run URL cannot be found.
- **Line**: 174
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:174](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`

#### `log_error_once`

- **Type**: function
- **Description**: Log an error once.

Args:
    method: The method that raised the exception.
    exception: The exception that was raised.
- **Line**: 36
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:36](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `method`, `exception`

#### `on_chat_model_start`

- **Type**: function
- **Description**: Start a trace for an LLM run.

Args:
    serialized: The serialized model.
    messages: The messages.
    run_id: The run ID.
    tags: The tags.
    parent_run_id: The parent run ID.
    metadata: T
- **Line**: 119
- **Reference**: [libs/core/langchain_core/tracers/langchain.py:119](../libs/core/langchain_core/tracers/langchain_docs.md)
- **Arguments**: `self`, `serialized`, `messages`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `concurrent.futures.ThreadPoolExecutor`

- **Type**: import
- **Description**: Imported module or function: concurrent.futures.ThreadPoolExecutor

#### `datetime.datetime`

- **Type**: import
- **Description**: Imported module or function: datetime.datetime

#### `datetime.timezone`

- **Type**: import
- **Description**: Imported module or function: datetime.timezone

#### `langchain_core.env.get_runtime_environment`

- **Type**: import
- **Description**: Imported module or function: langchain_core.env.get_runtime_environment

#### `langchain_core.load.dumpd`

- **Type**: import
- **Description**: Imported module or function: langchain_core.load.dumpd

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.outputs.ChatGenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGenerationChunk

#### `langchain_core.outputs.GenerationChunk`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.GenerationChunk

#### `langchain_core.tracers.base.BaseTracer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.base.BaseTracer

#### `langchain_core.tracers.schemas.Run`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.schemas.Run

#### `langsmith.Client`

- **Type**: import
- **Description**: Imported module or function: langsmith.Client

#### `langsmith.get_tracing_context`

- **Type**: import
- **Description**: Imported module or function: langsmith.get_tracing_context

#### `langsmith.run_trees`

- **Type**: import
- **Description**: Imported module or function: langsmith.run_trees

#### `langsmith.utils`

- **Type**: import
- **Description**: Imported module or function: langsmith.utils

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `BaseTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Drop`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Errors`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Implementation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `LangSmith`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `LangSmithError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `PLW0603`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `POSTS`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Persist`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Retrying`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `SLF001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `SharedTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Start`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `ThreadPoolExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Tracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Update`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `Wait`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `__disabled`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `_get_run`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `assume`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `attempt`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `avoiding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/langchain.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
