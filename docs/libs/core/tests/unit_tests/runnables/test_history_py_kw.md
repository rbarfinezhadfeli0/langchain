# Keywords: libs/core/tests/unit_tests/runnables/test_history.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/runnables/test_history.py`.

---

### Classs

#### `LengthChatModel`

- **Type**: class
- **Description**: A fake chat model that returns the length of the messages passed in.
- **Line**: 256
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:256](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Methods**: `_generate`, `_llm_type`

#### `RunnableWithChatHistoryInput`

- **Type**: class
- **Description**: Class definition: RunnableWithChatHistoryInput
- **Line**: 432
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:432](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Methods**: 

#### `_RunnableLambdaWithRaiseError`

- **Type**: class
- **Description**: Class definition: _RunnableLambdaWithRaiseError
- **Line**: 776
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:776](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Methods**: `with_listeners`, `with_alisteners`

### Functions

#### `_fake_llm`

- **Type**: function
- **Description**: Function: _fake_llm
- **Line**: 758
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:758](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: `messages`

#### `_generate`

- **Type**: function
- **Description**: Top Level call.
- **Line**: 260
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:260](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: `self`, `messages`, `stop`, `run_manager`

#### `_get_get_session_history`

- **Type**: function
- **Description**: Function: _get_get_session_history
- **Line**: 38
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:38](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `_llm_type`

- **Type**: function
- **Description**: Function: _llm_type
- **Line**: 273
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:273](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: `self`

#### `create_tracer`

- **Type**: function
- **Description**: Function: create_tracer
- **Line**: 814
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:814](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: `config`

#### `get_session_history`

- **Type**: function
- **Description**: Function: get_session_history
- **Line**: 659
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:659](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: `user_id`, `conversation_id`

#### `test_get_input_schema_input_dict`

- **Type**: function
- **Description**: Function: test_get_input_schema_input_dict
- **Line**: 431
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:431](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_get_input_schema_input_messages`

- **Type**: function
- **Description**: Function: test_get_input_schema_input_messages
- **Line**: 501
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:501](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_get_output_messages_no_value_error`

- **Type**: function
- **Description**: Function: test_get_output_messages_no_value_error
- **Line**: 832
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:832](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_get_output_messages_with_value_error`

- **Type**: function
- **Description**: Function: test_get_output_messages_with_value_error
- **Line**: 851
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:851](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_get_output_schema`

- **Type**: function
- **Description**: Test get output schema.
- **Line**: 465
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:465](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_ignore_session_id`

- **Type**: function
- **Description**: Test without config.
- **Line**: 755
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:755](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_input_dict`

- **Type**: function
- **Description**: Function: test_input_dict
- **Line**: 114
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:114](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_input_dict_with_history_key`

- **Type**: function
- **Description**: Function: test_input_dict_with_history_key
- **Line**: 156
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:156](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_input_messages`

- **Type**: function
- **Description**: Function: test_input_messages
- **Line**: 54
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:54](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_input_messages_output_message`

- **Type**: function
- **Description**: Function: test_input_messages_output_message
- **Line**: 277
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:277](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_interfaces`

- **Type**: function
- **Description**: Function: test_interfaces
- **Line**: 30
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:30](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_output_dict`

- **Type**: function
- **Description**: Function: test_output_dict
- **Line**: 365
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:365](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

#### `test_output_message`

- **Type**: function
- **Description**: Function: test_output_message
- **Line**: 200
- **Reference**: [libs/core/tests/unit_tests/runnables/test_history.py:200](../libs/core/tests/unit_tests/runnables/test_history_docs.md)
- **Arguments**: 

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_core.callbacks.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForLLMRun

#### `langchain_core.chat_history.InMemoryChatMessageHistory`

- **Type**: import
- **Description**: Imported module or function: langchain_core.chat_history.InMemoryChatMessageHistory

#### `langchain_core.language_models.chat_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.chat_models.BaseChatModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.messages.SystemMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.SystemMessage

#### `langchain_core.outputs.ChatGeneration`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatGeneration

#### `langchain_core.outputs.ChatResult`

- **Type**: import
- **Description**: Imported module or function: langchain_core.outputs.ChatResult

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.base.RunnableBinding`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.RunnableBinding

#### `langchain_core.runnables.base.RunnableLambda`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.base.RunnableLambda

#### `langchain_core.runnables.config.RunnableConfig`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.config.RunnableConfig

#### `langchain_core.runnables.history.RunnableWithMessageHistory`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.history.RunnableWithMessageHistory

#### `langchain_core.runnables.utils.ConfigurableFieldSpec`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.ConfigurableFieldSpec

#### `langchain_core.runnables.utils.Input`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.Input

#### `langchain_core.runnables.utils.Output`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.Output

#### `langchain_core.tracers.Run`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.Run

#### `langchain_core.tracers.root_listeners.AsyncListener`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.root_listeners.AsyncListener

#### `langchain_core.tracers.root_listeners.AsyncRootListenersTracer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.root_listeners.AsyncRootListenersTracer

#### `langchain_core.tracers.root_listeners.RootListenersTracer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.root_listeners.RootListenersTracer

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.RootModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.RootModel

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `AsyncListener`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `AsyncRootListenersTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `ChatGeneration`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `ChatResult`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `ConfigurableFieldSpec`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `Conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `InMemoryChatMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `Level`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `RootListenersTracer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `RootModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `RunnableBinding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `RunnableLambda`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `RunnableWithChatHistoryOutput`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `RunnableWithMessageHistory`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `System`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `Unique`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `User`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `_kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `_schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `add_message`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `again`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `annotation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `bound`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `call`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/runnables/test_history.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
