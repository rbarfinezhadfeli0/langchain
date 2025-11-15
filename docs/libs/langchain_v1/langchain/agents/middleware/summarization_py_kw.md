# Keywords: libs/langchain_v1/langchain/agents/middleware/summarization.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain_v1/langchain/agents/middleware/summarization.py`.

---

### Classs

#### `SummarizationMiddleware`

- **Type**: class
- **Description**: Summarizes conversation history when token limits are approached.

This middleware monitors message token counts and automatically summarizes older
messages when a threshold is reached, preserving rec
- **Line**: 67
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:67](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Methods**: `__init__`, `before_model`, `_should_summarize`, `_determine_cutoff_index`, `_find_token_based_cutoff`, `_get_profile_limits`, `_validate_context_size`, `_build_new_messages`, `_ensure_message_ids`, `_partition_messages`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize summarization middleware.

Args:
    model: The language model to use for generating summaries.
    trigger: One or more thresholds that trigger summarization. Provide a single
        `Con
- **Line**: 75
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:75](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `model`

#### `_build_new_messages`

- **Type**: function
- **Description**: Function: _build_new_messages
- **Line**: 331
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:331](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `summary`

#### `_create_summary`

- **Type**: function
- **Description**: Generate summary for the given messages.
- **Line**: 420
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:420](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `messages_to_summarize`

#### `_cutoff_separates_tool_pair`

- **Type**: function
- **Description**: Check if cutoff separates an AI message from its corresponding tool messages.
- **Line**: 403
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:403](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `messages`, `ai_message_index`, `cutoff_index`, `tool_call_ids`

#### `_determine_cutoff_index`

- **Type**: function
- **Description**: Choose cutoff index respecting retention configuration.
- **Line**: 234
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:234](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `messages`

#### `_ensure_message_ids`

- **Type**: function
- **Description**: Ensure all messages have unique IDs for the add_messages reducer.
- **Line**: 336
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:336](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `messages`

#### `_extract_tool_call_ids`

- **Type**: function
- **Description**: Extract tool call IDs from an AI message.
- **Line**: 394
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:394](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `ai_message`

#### `_find_safe_cutoff`

- **Type**: function
- **Description**: Find safe cutoff point that preserves AI/Tool message pairs.

Returns the index where messages can be safely cut without separating
related AI and Tool messages. Returns 0 if no safe cutoff is found.
- **Line**: 353
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:353](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `messages`, `messages_to_keep`

#### `_find_token_based_cutoff`

- **Type**: function
- **Description**: Find cutoff index based on target token retention.
- **Line**: 246
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:246](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `messages`

#### `_get_profile_limits`

- **Type**: function
- **Description**: Retrieve max input token limit from the model profile.
- **Line**: 298
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:298](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`

#### `_has_tool_calls`

- **Type**: function
- **Description**: Check if message is an AI message with tool calls.
- **Line**: 388
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:388](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `message`

#### `_is_safe_cutoff_point`

- **Type**: function
- **Description**: Check if cutting at index would separate AI/Tool message pairs.
- **Line**: 370
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:370](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `messages`, `cutoff_index`

#### `_partition_messages`

- **Type**: function
- **Description**: Partition messages into those to summarize and those to preserve.
- **Line**: 342
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:342](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `conversation_messages`, `cutoff_index`

#### `_should_summarize`

- **Type**: function
- **Description**: Determine whether summarization should run for the current token usage.
- **Line**: 213
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:213](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `messages`, `total_tokens`

#### `_trim_messages_for_summary`

- **Type**: function
- **Description**: Trim messages to fit within summary generation limits.
- **Line**: 452
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:452](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `messages`

#### `_validate_context_size`

- **Type**: function
- **Description**: Validate context configuration tuples.
- **Line**: 315
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:315](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `context`, `parameter_name`

#### `before_model`

- **Type**: function
- **Description**: Process messages before model invocation, potentially triggering summarization.
- **Line**: 159
- **Reference**: [libs/langchain_v1/langchain/agents/middleware/summarization.py:159](../libs/langchain_v1/langchain/agents/middleware/summarization_docs.md)
- **Arguments**: `self`, `state`, `runtime`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Iterable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Iterable

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `AgentMiddleware`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `AgentState`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `AnyMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `BLE001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Because`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Carefully`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Choose`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Context`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `ContextFraction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `ContextMessages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `ContextSize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `ContextTokens`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `DeprecationWarning`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Ensure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Extract`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Extraction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Fractional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Function`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `MessageLikeRepresentation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Messages`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `ONLY`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py

#### `Partition`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain_v1/langchain/agents/middleware/summarization.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
