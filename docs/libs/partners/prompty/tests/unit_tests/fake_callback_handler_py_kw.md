# Keywords: libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/prompty/tests/unit_tests/fake_callback_handler.py`.

---

### Classs

#### `BaseFakeCallbackHandler`

- **Type**: class
- **Description**: Base fake callback handler for testing.
- **Line**: 12
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:12](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Methods**: 

#### `BaseFakeCallbackHandlerMixin`

- **Type**: class
- **Description**: Base fake callback handler mixin for testing.
- **Line**: 47
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:47](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Methods**: `on_llm_start_common`, `on_llm_end_common`, `on_llm_error_common`, `on_llm_new_token_common`, `on_retry_common`, `on_chain_start_common`, `on_chain_end_common`, `on_chain_error_common`, `on_tool_start_common`, `on_tool_end_common`

#### `FakeAsyncCallbackHandler`

- **Type**: class
- **Description**: Fake async callback handler for testing.
- **Line**: 281
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:281](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Methods**: `ignore_llm`, `ignore_chain`, `ignore_agent`, `__deepcopy__`

#### `FakeCallbackHandler`

- **Type**: class
- **Description**: Fake callback handler for testing.
- **Line**: 117
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:117](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Methods**: `__init__`, `ignore_llm`, `ignore_chain`, `ignore_agent`, `ignore_retriever`, `on_llm_start`, `on_llm_new_token`, `on_llm_end`, `on_llm_error`, `on_retry`

#### `FakeCallbackHandlerWithChatStart`

- **Type**: class
- **Description**: Class definition: FakeCallbackHandlerWithChatStart
- **Line**: 267
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:267](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Methods**: `on_chat_model_start`

### Functions

#### `__deepcopy__`

- **Type**: function
- **Description**: Function: __deepcopy__
- **Line**: 396
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:396](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`, `memo`

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 120
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:120](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `ignore_agent`

- **Type**: function
- **Description**: Whether to ignore agent callbacks.
- **Line**: 295
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:295](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `ignore_chain`

- **Type**: function
- **Description**: Whether to ignore chain callbacks.
- **Line**: 290
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:290](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `ignore_llm`

- **Type**: function
- **Description**: Whether to ignore LLM callbacks.
- **Line**: 285
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:285](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `ignore_retriever`

- **Type**: function
- **Description**: Whether to ignore retriever callbacks.
- **Line**: 140
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:140](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_agent_action`

- **Type**: function
- **Description**: Function: on_agent_action
- **Line**: 220
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:220](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_agent_action_common`

- **Type**: function
- **Description**: Function: on_agent_action_common
- **Line**: 89
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:89](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_agent_finish`

- **Type**: function
- **Description**: Function: on_agent_finish
- **Line**: 227
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:227](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_agent_finish_common`

- **Type**: function
- **Description**: Function: on_agent_finish_common
- **Line**: 93
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:93](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_chain_end`

- **Type**: function
- **Description**: Function: on_chain_end
- **Line**: 185
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:185](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_chain_end_common`

- **Type**: function
- **Description**: Function: on_chain_end_common
- **Line**: 71
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:71](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_chain_error`

- **Type**: function
- **Description**: Function: on_chain_error
- **Line**: 192
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:192](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_chain_error_common`

- **Type**: function
- **Description**: Function: on_chain_error_common
- **Line**: 75
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:75](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_chain_start`

- **Type**: function
- **Description**: Function: on_chain_start
- **Line**: 178
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:178](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_chain_start_common`

- **Type**: function
- **Description**: Function: on_chain_start_common
- **Line**: 67
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:67](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_chat_model_start`

- **Type**: function
- **Description**: Function: on_chat_model_start
- **Line**: 268
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:268](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`, `serialized`, `messages`

#### `on_chat_model_start_common`

- **Type**: function
- **Description**: Function: on_chat_model_start_common
- **Line**: 97
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:97](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_llm_end`

- **Type**: function
- **Description**: Function: on_llm_end
- **Line**: 157
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:157](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_llm_end_common`

- **Type**: function
- **Description**: Function: on_llm_end_common
- **Line**: 54
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:54](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_llm_error`

- **Type**: function
- **Description**: Function: on_llm_error
- **Line**: 164
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:164](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_llm_error_common`

- **Type**: function
- **Description**: Function: on_llm_error_common
- **Line**: 58
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:58](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_llm_new_token`

- **Type**: function
- **Description**: Function: on_llm_new_token
- **Line**: 150
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:150](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_llm_new_token_common`

- **Type**: function
- **Description**: Function: on_llm_new_token_common
- **Line**: 61
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:61](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_llm_start`

- **Type**: function
- **Description**: Function: on_llm_start
- **Line**: 144
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:144](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`, `serialized`, `prompts`

#### `on_llm_start_common`

- **Type**: function
- **Description**: Function: on_llm_start_common
- **Line**: 50
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:50](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_retriever_end`

- **Type**: function
- **Description**: Function: on_retriever_end
- **Line**: 248
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:248](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_retriever_end_common`

- **Type**: function
- **Description**: Function: on_retriever_end_common
- **Line**: 108
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:108](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_retriever_error`

- **Type**: function
- **Description**: Function: on_retriever_error
- **Line**: 255
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:255](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_retriever_error_common`

- **Type**: function
- **Description**: Function: on_retriever_error_common
- **Line**: 112
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:112](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_retriever_start`

- **Type**: function
- **Description**: Function: on_retriever_start
- **Line**: 241
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:241](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_retriever_start_common`

- **Type**: function
- **Description**: Function: on_retriever_start_common
- **Line**: 104
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:104](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_retry`

- **Type**: function
- **Description**: Function: on_retry
- **Line**: 171
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:171](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_retry_common`

- **Type**: function
- **Description**: Function: on_retry_common
- **Line**: 64
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:64](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_text`

- **Type**: function
- **Description**: Function: on_text
- **Line**: 234
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:234](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_text_common`

- **Type**: function
- **Description**: Function: on_text_common
- **Line**: 101
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:101](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_tool_end`

- **Type**: function
- **Description**: Function: on_tool_end
- **Line**: 206
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:206](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_tool_end_common`

- **Type**: function
- **Description**: Function: on_tool_end_common
- **Line**: 82
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:82](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_tool_error`

- **Type**: function
- **Description**: Function: on_tool_error
- **Line**: 213
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:213](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_tool_error_common`

- **Type**: function
- **Description**: Function: on_tool_error_common
- **Line**: 86
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:86](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_tool_start`

- **Type**: function
- **Description**: Function: on_tool_start
- **Line**: 199
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:199](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

#### `on_tool_start_common`

- **Type**: function
- **Description**: Function: on_tool_start_common
- **Line**: 78
- **Reference**: [libs/partners/prompty/tests/unit_tests/fake_callback_handler.py:78](../libs/partners/prompty/tests/unit_tests/fake_callback_handler_docs.md)
- **Arguments**: `self`

### Imports

#### `itertools.chain`

- **Type**: import
- **Description**: Imported module or function: itertools.chain

#### `langchain_core.callbacks.AsyncCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.AsyncCallbackHandler

#### `langchain_core.callbacks.BaseCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.BaseCallbackHandler

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `uuid.UUID`

- **Type**: import
- **Description**: Imported module or function: uuid.UUID

### Identifiers

#### `AsyncCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `Overriding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `agent_actions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `agent_ends`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `chain_ends`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `chain_starts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `chat_model_starts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `counters`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `debugging`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `easier`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `ends`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `equal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `errors`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `failing`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `fake_id`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `finer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `grained`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `handler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `handlers`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `ignore_agent_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `ignore_chain_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `ignore_chat_model_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `ignore_llm_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `ignore_retriever_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `input_prompts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/prompty/tests/unit_tests/fake_callback_handler.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
