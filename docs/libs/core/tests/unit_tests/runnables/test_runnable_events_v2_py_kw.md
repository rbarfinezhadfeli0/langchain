# Keywords: libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py`.

---

### Classs

#### `AwhileMaker`

- **Type**: class
- **Description**: Class definition: AwhileMaker
- **Line**: 2538
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:2538](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Methods**: `__init__`, `reset`

#### `HardCodedRetriever`

- **Type**: class
- **Description**: Class definition: HardCodedRetriever
- **Line**: 1215
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:1215](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Methods**: `_get_relevant_documents`

#### `InMemoryHistory`

- **Type**: class
- **Description**: In memory implementation of chat message history.
- **Line**: 1910
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:1910](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Methods**: `add_message`, `clear`

#### `StreamingRunnable`

- **Type**: class
- **Description**: A custom runnable used for testing purposes.
- **Line**: 2125
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:2125](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Methods**: `__init__`, `invoke`, `stream`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 2539
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:2539](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Arguments**: `self`

#### `_get_output_messages`

- **Type**: function
- **Description**: Function: _get_output_messages
- **Line**: 1968
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:1968](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Arguments**: 

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Function: _get_relevant_documents
- **Line**: 1219
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:1219](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Arguments**: `self`, `query`

#### `_with_nulled_run_id`

- **Type**: function
- **Description**: Removes the run IDs from events.
- **Line**: 58
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:58](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Arguments**: `events`

#### `add_message`

- **Type**: function
- **Description**: Add a self-created message to the store.
- **Line**: 1920
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:1920](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Arguments**: `self`, `message`

#### `add_one`

- **Type**: function
- **Description**: Function: add_one
- **Line**: 2108
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:2108](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Arguments**: `x`

#### `add_one_proxy`

- **Type**: function
- **Description**: Function: add_one_proxy
- **Line**: 2113
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:2113](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Arguments**: `x`, `config`

#### `bar`

- **Type**: function
- **Description**: Function: bar
- **Line**: 1497
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:1497](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Arguments**: `a`

#### `clear`

- **Type**: function
- **Description**: Function: clear
- **Line**: 1924
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:1924](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Arguments**: `self`

#### `collect_errors`

- **Type**: function
- **Description**: Function: collect_errors
- **Line**: 1965
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:1965](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Arguments**: `fn`

#### `concat`

- **Type**: function
- **Description**: A tool that does nothing.
- **Line**: 1396
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py:1396](../libs/core/tests/unit_tests/runnables/test_runnable_events_v2_docs.md)
- **Arguments**: `a`, `b`

### Imports

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `blockbuster.BlockBuster`

- **Type**: import
- **Description**: Imported module or function: blockbuster.BlockBuster

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Iterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `ARG001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Attention`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `BaseChatMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `BlockBuster`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `CancelledError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `ChatPromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Collect`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `ConfigurableField`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Converts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Event`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `FakeStreamingListLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Goodbye`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Ignoring`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Includes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Looks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Module`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py

#### `Removes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v2.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
