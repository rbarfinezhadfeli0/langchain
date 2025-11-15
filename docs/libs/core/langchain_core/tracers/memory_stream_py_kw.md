# Keywords: libs/core/langchain_core/tracers/memory_stream.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tracers/memory_stream.py`.

---

### Classs

#### `_MemoryStream`

- **Type**: class
- **Description**: Stream data from a writer to a reader even if they are in different threads.

Uses asyncio queues to communicate between two co-routines. This implementation
should work even if the writer and reader 
- **Line**: 104
- **Reference**: [libs/core/langchain_core/tracers/memory_stream.py:104](../libs/core/langchain_core/tracers/memory_stream_docs.md)
- **Methods**: `__init__`, `get_send_stream`, `get_receive_stream`

#### `_ReceiveStream`

- **Type**: class
- **Description**: Class definition: _ReceiveStream
- **Line**: 84
- **Reference**: [libs/core/langchain_core/tracers/memory_stream.py:84](../libs/core/langchain_core/tracers/memory_stream_docs.md)
- **Methods**: `__init__`

#### `_SendStream`

- **Type**: class
- **Description**: Class definition: _SendStream
- **Line**: 20
- **Reference**: [libs/core/langchain_core/tracers/memory_stream.py:20](../libs/core/langchain_core/tracers/memory_stream_docs.md)
- **Methods**: `__init__`, `send_nowait`, `close`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create a channel for the given loop.

Args:
    loop: The event loop to use for the channel. The reader is assumed
          to be running in the same loop as the one passed to this constructor.
     
- **Line**: 117
- **Reference**: [libs/core/langchain_core/tracers/memory_stream.py:117](../libs/core/langchain_core/tracers/memory_stream_docs.md)
- **Arguments**: `self`, `loop`

#### `close`

- **Type**: function
- **Description**: Schedule the done object write the queue using the original loop.

This is a non-blocking call.

Raises:
    RuntimeError: If the event loop is already closed when trying to write
                    
- **Line**: 68
- **Reference**: [libs/core/langchain_core/tracers/memory_stream.py:68](../libs/core/langchain_core/tracers/memory_stream_docs.md)
- **Arguments**: `self`

#### `get_receive_stream`

- **Type**: function
- **Description**: Get a reader for the channel.

Returns:
    The reader for the channel.
- **Line**: 139
- **Reference**: [libs/core/langchain_core/tracers/memory_stream.py:139](../libs/core/langchain_core/tracers/memory_stream_docs.md)
- **Arguments**: `self`

#### `get_send_stream`

- **Type**: function
- **Description**: Get a writer for the channel.

Returns:
    The writer for the channel.
- **Line**: 129
- **Reference**: [libs/core/langchain_core/tracers/memory_stream.py:129](../libs/core/langchain_core/tracers/memory_stream_docs.md)
- **Arguments**: `self`

#### `send_nowait`

- **Type**: function
- **Description**: Schedule the item to be written to the queue using the original loop.

This is a non-blocking call.

Args:
    item: The item to write to the queue.

Raises:
    RuntimeError: If the event loop is alr
- **Line**: 46
- **Reference**: [libs/core/langchain_core/tracers/memory_stream.py:46](../libs/core/langchain_core/tracers/memory_stream_docs.md)
- **Arguments**: `self`, `item`

### Imports

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `asyncio.AbstractEventLoop`

- **Type**: import
- **Description**: Imported module or function: asyncio.AbstractEventLoop

#### `asyncio.Queue`

- **Type**: import
- **Description**: Imported module or function: asyncio.Queue

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `typing.Generic`

- **Type**: import
- **Description**: Imported module or function: typing.Generic

#### `typing.TypeVar`

- **Type**: import
- **Description**: Imported module or function: typing.TypeVar

### Identifiers

#### `AbstractEventLoop`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Generic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Module`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Queue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Raise`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `RuntimeError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Schedule`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Special`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Stream`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `TypeVar`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Useful`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `Uses`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `When`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `__aiter__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `_done`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `_is_closed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `_loop`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `_queue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `_reader_loop`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `aclose`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `already`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `assumed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `asynchronous`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `awaited`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `background`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `belong`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `blocking`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `call_soon_threadsafe`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `channel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `closed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py

#### `code`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/memory_stream.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
