# Keywords: libs/core/langchain_core/tracers/event_stream.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tracers/event_stream.py`.

---

### Classs

#### `RunInfo`

- **Type**: class
- **Description**: Information about a run.

This is used to keep track of the metadata associated with a run.
- **Line**: 57
- **Reference**: [libs/core/langchain_core/tracers/event_stream.py:57](../libs/core/langchain_core/tracers/event_stream_docs.md)
- **Methods**: 

#### `_AstreamEventsCallbackHandler`

- **Type**: class
- **Description**: An implementation of an async callback handler for astream events.
- **Line**: 92
- **Reference**: [libs/core/langchain_core/tracers/event_stream.py:92](../libs/core/langchain_core/tracers/event_stream_docs.md)
- **Methods**: `__init__`, `_get_parent_ids`, `_send`, `__aiter__`, `tap_output_iter`, `_write_run_start_info`, `_get_tool_run_info_with_inputs`, `__deepcopy__`, `__copy__`

### Functions

#### `__aiter__`

- **Type**: function
- **Description**: Iterate over the receive stream.

Returns:
    An async iterator over the receive stream.
- **Line**: 163
- **Reference**: [libs/core/langchain_core/tracers/event_stream.py:163](../libs/core/langchain_core/tracers/event_stream_docs.md)
- **Arguments**: `self`

#### `__copy__`

- **Type**: function
- **Description**: Return self.
- **Line**: 803
- **Reference**: [libs/core/langchain_core/tracers/event_stream.py:803](../libs/core/langchain_core/tracers/event_stream_docs.md)
- **Arguments**: `self`

#### `__deepcopy__`

- **Type**: function
- **Description**: Return self.
- **Line**: 799
- **Reference**: [libs/core/langchain_core/tracers/event_stream.py:799](../libs/core/langchain_core/tracers/event_stream_docs.md)
- **Arguments**: `self`, `memo`

#### `__init__`

- **Type**: function
- **Description**: Initialize the tracer.
- **Line**: 95
- **Reference**: [libs/core/langchain_core/tracers/event_stream.py:95](../libs/core/langchain_core/tracers/event_stream_docs.md)
- **Arguments**: `self`

#### `_assign_name`

- **Type**: function
- **Description**: Assign a name to a run.
- **Line**: 77
- **Reference**: [libs/core/langchain_core/tracers/event_stream.py:77](../libs/core/langchain_core/tracers/event_stream_docs.md)
- **Arguments**: `name`, `serialized`

#### `_get_parent_ids`

- **Type**: function
- **Description**: Get the parent IDs of a run (non-recursively) cast to strings.
- **Line**: 139
- **Reference**: [libs/core/langchain_core/tracers/event_stream.py:139](../libs/core/langchain_core/tracers/event_stream_docs.md)
- **Arguments**: `self`, `run_id`

#### `_get_tool_run_info_with_inputs`

- **Type**: function
- **Description**: Get run info for a tool and extract inputs, with validation.

Args:
    run_id: The run ID of the tool.

Returns:
    A tuple of (run_info, inputs).

Raises:
    AssertionError: If the run ID is a too
- **Line**: 614
- **Reference**: [libs/core/langchain_core/tracers/event_stream.py:614](../libs/core/langchain_core/tracers/event_stream_docs.md)
- **Arguments**: `self`, `run_id`

#### `_send`

- **Type**: function
- **Description**: Send an event to the stream.
- **Line**: 158
- **Reference**: [libs/core/langchain_core/tracers/event_stream.py:158](../libs/core/langchain_core/tracers/event_stream_docs.md)
- **Arguments**: `self`, `event`, `event_type`

#### `_write_run_start_info`

- **Type**: function
- **Description**: Update the run info.
- **Line**: 277
- **Reference**: [libs/core/langchain_core/tracers/event_stream.py:277](../libs/core/langchain_core/tracers/event_stream_docs.md)
- **Arguments**: `self`, `run_id`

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

#### `contextlib`

- **Type**: import
- **Description**: Imported module or function: contextlib

### Identifiers

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `AssertionError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Assign`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `AsyncCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `AsyncCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `BEFORE`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `BaseMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Cancel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `CancelledError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Clean`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `CustomStreamEvent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Elements`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Encountered`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `EventData`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Finally`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `GCed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Implementation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Include`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Information`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Internal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Iterate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `LogEntry`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `LogStreamCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `NotRequired`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Parent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/event_stream.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
