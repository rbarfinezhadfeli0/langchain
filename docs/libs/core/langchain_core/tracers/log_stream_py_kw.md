# Keywords: libs/core/langchain_core/tracers/log_stream.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tracers/log_stream.py`.

---

### Classs

#### `LogEntry`

- **Type**: class
- **Description**: A single entry in the run log.
- **Line**: 40
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:40](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Methods**: 

#### `LogStreamCallbackHandler`

- **Type**: class
- **Description**: Tracer that streams run logs to a stream.
- **Line**: 209
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:209](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Methods**: `__init__`, `__aiter__`, `send`, `tap_output_iter`, `include_run`, `_persist_run`, `_on_run_create`, `_on_run_update`, `_on_llm_new_token`

#### `RunLog`

- **Type**: class
- **Description**: Run log.
- **Line**: 145
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:145](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Methods**: `__init__`, `__add__`, `__repr__`, `__eq__`

#### `RunLogPatch`

- **Type**: class
- **Description**: Patch to the run log.
- **Line**: 95
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:95](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Methods**: `__init__`, `__add__`, `__repr__`, `__eq__`

#### `RunState`

- **Type**: class
- **Description**: State of the run.
- **Line**: 71
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:71](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Methods**: 

### Functions

#### `__add__`

- **Type**: function
- **Description**: Combine two `RunLog`s.

Args:
    other: The other `RunLog` or `RunLogPatch` to combine with.

Raises:
    TypeError: If the other object is not a `RunLog` or `RunLogPatch`.

Returns:
    A new `RunLo
- **Line**: 161
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:161](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `self`, `other`

#### `__aiter__`

- **Type**: function
- **Description**: Iterate over the stream of run logs.

Returns:
    An async iterator over the run log patches.
- **Line**: 279
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:279](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `self`

#### `__eq__`

- **Type**: function
- **Description**: Check if two `RunLog`s are equal.

Args:
    other: The other `RunLog` to compare to.

Returns:
    `True` if the `RunLog`s are equal, `False` otherwise.
- **Line**: 186
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:186](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `self`, `other`

#### `__init__`

- **Type**: function
- **Description**: A tracer that streams run logs to a stream.

Args:
    auto_close: Whether to close the stream when the root run finishes.
    include_names: Only include runs from Runnables with matching names.
    
- **Line**: 212
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:212](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `self`

#### `__repr__`

- **Type**: function
- **Description**: Function: __repr__
- **Line**: 182
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:182](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `self`

#### `_astream_log_implementation`

- **Type**: function
- **Description**: Function: _astream_log_implementation
- **Line**: 630
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:630](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `runnable`, `value`, `config`

#### `_get_standardized_inputs`

- **Type**: function
- **Description**: Extract standardized inputs from a run.

Standardizes the inputs based on the type of the runnable used.

Args:
    run: Run object
    schema_format: The schema format to use.

Returns:
    Valid inp
- **Line**: 542
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:542](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `run`, `schema_format`

#### `_get_standardized_outputs`

- **Type**: function
- **Description**: Extract standardized output from a run.

Standardizes the outputs based on the type of the runnable used.

Args:
    run: the run object.
    schema_format: The schema format to use.

Returns:
    An 
- **Line**: 584
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:584](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `run`, `schema_format`

#### `_on_llm_new_token`

- **Type**: function
- **Description**: Process new LLM token.
- **Line**: 514
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:514](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `self`, `run`, `token`, `chunk`

#### `_on_run_create`

- **Type**: function
- **Description**: Start a run.
- **Line**: 411
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:411](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `self`, `run`

#### `_on_run_update`

- **Type**: function
- **Description**: Finish a run.
- **Line**: 468
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:468](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `self`, `run`

#### `_persist_run`

- **Type**: function
- **Description**: Function: _persist_run
- **Line**: 406
- **Reference**: [libs/core/langchain_core/tracers/log_stream.py:406](../libs/core/langchain_core/tracers/log_stream_docs.md)
- **Arguments**: `self`, `run`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `collections.defaultdict`

- **Type**: import
- **Description**: Imported module or function: collections.defaultdict

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

#### `copy`

- **Type**: import
- **Description**: Imported module or function: copy

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Assign`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `BaseTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `CancelledError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Client`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Combine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Current`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Exclude`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Finish`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Implementation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Iterate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `JSONPatch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `JsonPatch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Lock`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Patch`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Primarily`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Reconstruction`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Replace`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/log_stream.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
