# Keywords: libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py`.

---

### Classs

#### `HardCodedRetriever`

- **Type**: class
- **Description**: Class definition: HardCodedRetriever
- **Line**: 1232
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:1232](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Methods**: `_get_relevant_documents`

#### `InMemoryHistory`

- **Type**: class
- **Description**: In memory implementation of chat message history.
- **Line**: 1959
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:1959](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Methods**: `add_message`, `clear`

### Functions

#### `_assert_events_equal_allow_superset_metadata`

- **Type**: function
- **Description**: Assert that the events are equal.
- **Line**: 62
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:62](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `events`, `expected`

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Function: _get_relevant_documents
- **Line**: 1236
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:1236](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `self`, `query`

#### `_with_nulled_run_id`

- **Type**: function
- **Description**: Removes the run IDs from events.
- **Line**: 38
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:38](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `events`

#### `add_message`

- **Type**: function
- **Description**: Add a self-created message to the store.
- **Line**: 1969
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:1969](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `self`, `message`

#### `add_one`

- **Type**: function
- **Description**: Function: add_one
- **Line**: 2146
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:2146](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `x`

#### `add_one_`

- **Type**: function
- **Description**: Function: add_one_
- **Line**: 2102
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:2102](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `x`

#### `add_one_proxy`

- **Type**: function
- **Description**: Function: add_one_proxy
- **Line**: 2151
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:2151](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `x`, `config`

#### `bar`

- **Type**: function
- **Description**: Function: bar
- **Line**: 1535
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:1535](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `a`

#### `clear`

- **Type**: function
- **Description**: Function: clear
- **Line**: 1973
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:1973](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `self`

#### `concat`

- **Type**: function
- **Description**: A tool that does nothing.
- **Line**: 1434
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:1434](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `a`, `b`

#### `fail`

- **Type**: function
- **Description**: Simple func.
- **Line**: 1648
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:1648](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `_`

#### `foo`

- **Type**: function
- **Description**: Function: foo
- **Line**: 1532
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:1532](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `a`

#### `format_docs`

- **Type**: function
- **Description**: Format the docs.
- **Line**: 1324
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:1324](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `docs`

#### `get_by_session_id`

- **Type**: function
- **Description**: Get a chat message history.
- **Line**: 1980
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:1980](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `session_id`

#### `get_docs`

- **Type**: function
- **Description**: Hello Doc.
- **Line**: 90
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:90](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `x`

#### `i_dont_stream`

- **Type**: function
- **Description**: Function: i_dont_stream
- **Line**: 557
- **Reference**: [libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py:557](../libs/core/tests/unit_tests/runnables/test_runnable_events_v1_docs.md)
- **Arguments**: `value`, `config`

### Imports

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.AsyncIterator`

- **Type**: import
- **Description**: Imported module or function: collections.abc.AsyncIterator

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `itertools.cycle`

- **Type**: import
- **Description**: Imported module or function: itertools.cycle

#### `langchain_core.callbacks.CallbackManagerForRetrieverRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForRetrieverRun

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.chat_history.BaseChatMessageHistory`

- **Type**: import
- **Description**: Imported module or function: langchain_core.chat_history.BaseChatMessageHistory

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `ARG001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Attention`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `BaseChatMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `ChatPromptValue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Collect`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `ConfigurableField`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Converts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Event`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `FakeStreamingListLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Generation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Goodbye`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Messages`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Module`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Need`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Parent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Removes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Reverse`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `RunnableConfigurableFields`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `RunnableSequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `RunnableWithMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `Simple`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py

#### `StreamEvent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_runnable_events_v1.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
