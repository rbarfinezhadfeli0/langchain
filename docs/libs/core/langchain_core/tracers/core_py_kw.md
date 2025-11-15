# Keywords: libs/core/langchain_core/tracers/core.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/tracers/core.py`.

---

### Classs

#### `_TracerCore`

- **Type**: class
- **Description**: Abstract base class for tracers.

This class provides common methods, and reusable methods for tracers.
- **Line**: 40
- **Reference**: [libs/core/langchain_core/tracers/core.py:40](../libs/core/langchain_core/tracers/core_docs.md)
- **Methods**: `__init__`, `_persist_run`, `_add_child_run`, `_get_stacktrace`, `_start_trace`, `_get_run`, `_create_chat_model_run`, `_create_llm_run`, `_llm_run_with_token_event`, `_llm_run_with_retry_event`

### Functions

#### `__copy__`

- **Type**: function
- **Description**: Return self copied.
- **Line**: 527
- **Reference**: [libs/core/langchain_core/tracers/core.py:527](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`

#### `__deepcopy__`

- **Type**: function
- **Description**: Return self deepcopied.
- **Line**: 523
- **Reference**: [libs/core/langchain_core/tracers/core.py:523](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `memo`

#### `__init__`

- **Type**: function
- **Description**: Initialize the tracer.

Args:
    _schema_format: Primarily changes how the inputs and outputs are
        handled. For internal use only. This API will change.

        - 'original' is the format use
- **Line**: 48
- **Reference**: [libs/core/langchain_core/tracers/core.py:48](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`

#### `_add_child_run`

- **Type**: function
- **Description**: Add child run to a chain run or tool run.
- **Line**: 86
- **Reference**: [libs/core/langchain_core/tracers/core.py:86](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `parent_run`, `child_run`

#### `_complete_chain_run`

- **Type**: function
- **Description**: Update a chain run with outputs and end time.
- **Line**: 365
- **Reference**: [libs/core/langchain_core/tracers/core.py:365](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `outputs`, `run_id`, `inputs`

#### `_complete_llm_run`

- **Type**: function
- **Description**: Function: _complete_llm_run
- **Line**: 269
- **Reference**: [libs/core/langchain_core/tracers/core.py:269](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `response`, `run_id`

#### `_complete_retrieval_run`

- **Type**: function
- **Description**: Update a retrieval run with outputs and end time.
- **Line**: 495
- **Reference**: [libs/core/langchain_core/tracers/core.py:495](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `documents`, `run_id`

#### `_complete_tool_run`

- **Type**: function
- **Description**: Update a tool run with outputs and end time.
- **Line**: 439
- **Reference**: [libs/core/langchain_core/tracers/core.py:439](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `output`, `run_id`

#### `_create_chain_run`

- **Type**: function
- **Description**: Create a chain Run.
- **Line**: 313
- **Reference**: [libs/core/langchain_core/tracers/core.py:313](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `serialized`, `inputs`, `run_id`, `tags`, `parent_run_id`, `metadata`, `run_type`, `name`

#### `_create_chat_model_run`

- **Type**: function
- **Description**: Create a chat model run.
- **Line**: 146
- **Reference**: [libs/core/langchain_core/tracers/core.py:146](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `serialized`, `messages`, `run_id`, `tags`, `parent_run_id`, `metadata`, `name`

#### `_create_llm_run`

- **Type**: function
- **Description**: Create a llm run.
- **Line**: 190
- **Reference**: [libs/core/langchain_core/tracers/core.py:190](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `serialized`, `prompts`, `run_id`, `tags`, `parent_run_id`, `metadata`, `name`

#### `_create_retrieval_run`

- **Type**: function
- **Description**: Create a retrieval run.
- **Line**: 466
- **Reference**: [libs/core/langchain_core/tracers/core.py:466](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `serialized`, `query`, `run_id`, `parent_run_id`, `tags`, `metadata`, `name`

#### `_create_tool_run`

- **Type**: function
- **Description**: Create a tool run.
- **Line**: 399
- **Reference**: [libs/core/langchain_core/tracers/core.py:399](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `serialized`, `input_str`, `run_id`, `tags`, `parent_run_id`, `metadata`, `name`, `inputs`

#### `_end_trace`

- **Type**: function
- **Description**: End a trace for a run.

Args:
    run: The run.
- **Line**: 531
- **Reference**: [libs/core/langchain_core/tracers/core.py:531](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_errored_chain_run`

- **Type**: function
- **Description**: Function: _errored_chain_run
- **Line**: 385
- **Reference**: [libs/core/langchain_core/tracers/core.py:385](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `error`, `inputs`, `run_id`

#### `_errored_llm_run`

- **Type**: function
- **Description**: Function: _errored_llm_run
- **Line**: 289
- **Reference**: [libs/core/langchain_core/tracers/core.py:289](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `error`, `run_id`, `response`

#### `_errored_retrieval_run`

- **Type**: function
- **Description**: Function: _errored_retrieval_run
- **Line**: 512
- **Reference**: [libs/core/langchain_core/tracers/core.py:512](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `error`, `run_id`

#### `_errored_tool_run`

- **Type**: function
- **Description**: Update a tool run with error and end time.
- **Line**: 454
- **Reference**: [libs/core/langchain_core/tracers/core.py:454](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `error`, `run_id`

#### `_get_chain_inputs`

- **Type**: function
- **Description**: Get the inputs for a chain run.
- **Line**: 343
- **Reference**: [libs/core/langchain_core/tracers/core.py:343](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `inputs`

#### `_get_chain_outputs`

- **Type**: function
- **Description**: Get the outputs for a chain run.
- **Line**: 354
- **Reference**: [libs/core/langchain_core/tracers/core.py:354](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `outputs`

#### `_get_run`

- **Type**: function
- **Description**: Function: _get_run
- **Line**: 127
- **Reference**: [libs/core/langchain_core/tracers/core.py:127](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run_id`, `run_type`

#### `_get_stacktrace`

- **Type**: function
- **Description**: Get the stacktrace of the parent error.
- **Line**: 94
- **Reference**: [libs/core/langchain_core/tracers/core.py:94](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `error`

#### `_llm_run_with_retry_event`

- **Type**: function
- **Description**: Function: _llm_run_with_retry_event
- **Line**: 240
- **Reference**: [libs/core/langchain_core/tracers/core.py:240](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `retry_state`, `run_id`

#### `_llm_run_with_token_event`

- **Type**: function
- **Description**: Append token event to LLM run and return the run.
- **Line**: 219
- **Reference**: [libs/core/langchain_core/tracers/core.py:219](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `token`, `run_id`, `chunk`, `parent_run_id`

#### `_on_chain_end`

- **Type**: function
- **Description**: Process the Chain Run.

Args:
    run: The chain run.
- **Line**: 602
- **Reference**: [libs/core/langchain_core/tracers/core.py:602](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_chain_error`

- **Type**: function
- **Description**: Process the Chain Run upon error.

Args:
    run: The chain run.
- **Line**: 610
- **Reference**: [libs/core/langchain_core/tracers/core.py:610](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_chain_start`

- **Type**: function
- **Description**: Process the Chain Run upon start.

Args:
    run: The chain run.
- **Line**: 594
- **Reference**: [libs/core/langchain_core/tracers/core.py:594](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_chat_model_start`

- **Type**: function
- **Description**: Process the Chat Model Run upon start.

Args:
    run: The chat model run.
- **Line**: 642
- **Reference**: [libs/core/langchain_core/tracers/core.py:642](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_llm_end`

- **Type**: function
- **Description**: Process the LLM Run.

Args:
    run: The LLM run.
- **Line**: 578
- **Reference**: [libs/core/langchain_core/tracers/core.py:578](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_llm_error`

- **Type**: function
- **Description**: Process the LLM Run upon error.

Args:
    run: The LLM run.
- **Line**: 586
- **Reference**: [libs/core/langchain_core/tracers/core.py:586](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_llm_new_token`

- **Type**: function
- **Description**: Process new LLM token.

Args:
    run: The LLM run.
    token: The new token.
    chunk: Optional chunk.
- **Line**: 563
- **Reference**: [libs/core/langchain_core/tracers/core.py:563](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`, `token`, `chunk`

#### `_on_llm_start`

- **Type**: function
- **Description**: Process the LLM Run upon start.

Args:
    run: The LLM run.
- **Line**: 555
- **Reference**: [libs/core/langchain_core/tracers/core.py:555](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_retriever_end`

- **Type**: function
- **Description**: Process the Retriever Run.

Args:
    run: The retriever run.
- **Line**: 658
- **Reference**: [libs/core/langchain_core/tracers/core.py:658](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_retriever_error`

- **Type**: function
- **Description**: Process the Retriever Run upon error.

Args:
    run: The retriever run.
- **Line**: 666
- **Reference**: [libs/core/langchain_core/tracers/core.py:666](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_retriever_start`

- **Type**: function
- **Description**: Process the Retriever Run upon start.

Args:
    run: The retriever run.
- **Line**: 650
- **Reference**: [libs/core/langchain_core/tracers/core.py:650](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_run_create`

- **Type**: function
- **Description**: Process a run upon creation.

Args:
    run: The created run.
- **Line**: 539
- **Reference**: [libs/core/langchain_core/tracers/core.py:539](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_run_update`

- **Type**: function
- **Description**: Process a run upon update.

Args:
    run: The updated run.
- **Line**: 547
- **Reference**: [libs/core/langchain_core/tracers/core.py:547](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_tool_end`

- **Type**: function
- **Description**: Process the Tool Run.

Args:
    run: The tool run.
- **Line**: 626
- **Reference**: [libs/core/langchain_core/tracers/core.py:626](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_tool_error`

- **Type**: function
- **Description**: Process the Tool Run upon error.

Args:
    run: The tool run.
- **Line**: 634
- **Reference**: [libs/core/langchain_core/tracers/core.py:634](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_on_tool_start`

- **Type**: function
- **Description**: Process the Tool Run upon start.

Args:
    run: The tool run.
- **Line**: 618
- **Reference**: [libs/core/langchain_core/tracers/core.py:618](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_persist_run`

- **Type**: function
- **Description**: Persist a run.
- **Line**: 82
- **Reference**: [libs/core/langchain_core/tracers/core.py:82](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

#### `_start_trace`

- **Type**: function
- **Description**: Function: _start_trace
- **Line**: 103
- **Reference**: [libs/core/langchain_core/tracers/core.py:103](../libs/core/langchain_core/tracers/core_docs.md)
- **Arguments**: `self`, `run`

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

#### `collections.abc.Coroutine`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Coroutine

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `datetime.datetime`

- **Type**: import
- **Description**: Imported module or function: datetime.datetime

#### `datetime.timezone`

- **Type**: import
- **Description**: Imported module or function: datetime.timezone

### Identifiers

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Abstract`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `AssertionError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Changing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Chat`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `ChatGenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Cleared`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Coroutine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `E722`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Figure`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `GCed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `GenerationChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `LLMResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `ONLY`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Parent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Persist`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Primarily`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Process`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Retriever`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `RetryCallState`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `TracerException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Treating`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py

#### `Update`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/tracers/core.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
