# Keywords: libs/langchain/langchain_classic/agents/openai_assistant/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/openai_assistant/base.py`.

---

### Classs

#### `OpenAIAssistantAction`

- **Type**: class
- **Description**: AgentAction with info needed to submit custom tool output to existing run.

Args:
    tool_call_id: Tool call id.
    run_id: Run id.
    thread_id: Thread id
- **Line**: 51
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:51](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Methods**: `is_lc_serializable`

#### `OpenAIAssistantFinish`

- **Type**: class
- **Description**: AgentFinish with run and thread metadata.

Args:
    run_id: Run id.
    thread_id: Thread id.
- **Line**: 30
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:30](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Methods**: `is_lc_serializable`

#### `OpenAIAssistantRunnable`

- **Type**: class
- **Description**: Run an OpenAI Assistant.

Example using OpenAI tools:
    ```python
    from langchain_experimental.openai_assistant import OpenAIAssistantRunnable

    interpreter_assistant = OpenAIAssistantRunnable
- **Line**: 139
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:139](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Methods**: `_validate_async_client`, `create_assistant`, `invoke`, `_parse_intermediate_steps`, `_create_run`, `_create_thread_and_run`, `_get_response`, `_wait_for_run`

### Functions

#### `_create_run`

- **Type**: function
- **Description**: Function: _create_run
- **Line**: 542
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:542](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Arguments**: `self`, `input_dict`

#### `_create_thread_and_run`

- **Type**: function
- **Description**: Function: _create_thread_and_run
- **Line**: 566
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:566](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Arguments**: `self`, `input_dict`, `thread`

#### `_get_assistants_tool`

- **Type**: function
- **Description**: Convert a raw function/class to an OpenAI tool.

Note that OpenAI assistants supports several built-in tools,
such as "code_interpreter" and "file_search".
- **Line**: 118
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:118](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Arguments**: `tool`

#### `_get_openai_async_client`

- **Type**: function
- **Description**: Function: _get_openai_async_client
- **Line**: 90
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:90](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Arguments**: 

#### `_get_openai_client`

- **Type**: function
- **Description**: Function: _get_openai_client
- **Line**: 74
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:74](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Arguments**: 

#### `_get_response`

- **Type**: function
- **Description**: Function: _get_response
- **Line**: 589
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:589](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Arguments**: `self`, `run`

#### `_is_assistants_builtin_tool`

- **Type**: function
- **Description**: Determine if tool corresponds to OpenAI Assistants built-in.
- **Line**: 106
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:106](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Arguments**: `tool`

#### `_parse_intermediate_steps`

- **Type**: function
- **Description**: Function: _parse_intermediate_steps
- **Line**: 520
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:520](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Arguments**: `self`, `intermediate_steps`

#### `_validate_async_client`

- **Type**: function
- **Description**: Function: _validate_async_client
- **Line**: 245
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:245](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Arguments**: `self`

#### `_wait_for_run`

- **Type**: function
- **Description**: Function: _wait_for_run
- **Line**: 668
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:668](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Arguments**: `self`, `run_id`, `thread_id`

#### `create_assistant`

- **Type**: function
- **Description**: Create an OpenAI Assistant and instantiate the Runnable.

Args:
    name: Assistant name.
    instructions: Assistant instructions.
    tools: Assistant tools. Can be passed in OpenAI format or as Bas
- **Line**: 254
- **Reference**: [libs/langchain/langchain_classic/agents/openai_assistant/base.py:254](../libs/langchain/langchain_classic/agents/openai_assistant/base_docs.md)
- **Arguments**: `cls`, `name`, `instructions`, `tools`, `model`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Allow`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Appends`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Assistant`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Assistants`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `AsyncAzureOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `AsyncOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `AsyncOpenAIAssistantRunnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `AttributeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `AzureOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `BaseException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `BaseTools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Being`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `CallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `E2BDataAnalysisTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Existing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Frequency`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Full`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `MessageContentText`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `OutputType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Override`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `Overrides`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py

#### `PLR2004`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_assistant/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
