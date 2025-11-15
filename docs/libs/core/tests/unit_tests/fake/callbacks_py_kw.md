# Keywords: libs/core/tests/unit_tests/fake/callbacks.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/fake/callbacks.py`.

---

### Classs

#### `BaseFakeCallbackHandler`

- **Type**: class
- **Description**: Base fake callback handler for testing.
- **Line**: 14
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:14](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Methods**: 

#### `BaseFakeCallbackHandlerMixin`

- **Type**: class
- **Description**: Base fake callback handler mixin for testing.
- **Line**: 48
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:48](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Methods**: `on_llm_start_common`, `on_llm_end_common`, `on_llm_error_common`, `on_llm_new_token_common`, `on_retry_common`, `on_chain_start_common`, `on_chain_end_common`, `on_chain_error_common`, `on_tool_start_common`, `on_tool_end_common`

#### `FakeAsyncCallbackHandler`

- **Type**: class
- **Description**: Fake async callback handler for testing.
- **Line**: 298
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:298](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Methods**: `ignore_llm`, `ignore_chain`, `ignore_agent`, `__deepcopy__`

#### `FakeCallbackHandler`

- **Type**: class
- **Description**: Fake callback handler for testing.
- **Line**: 119
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:119](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Methods**: `ignore_llm`, `ignore_chain`, `ignore_agent`, `ignore_retriever`, `on_llm_start`, `on_llm_new_token`, `on_llm_end`, `on_llm_error`, `on_retry`, `on_chain_start`

#### `FakeCallbackHandlerWithChatStart`

- **Type**: class
- **Description**: Class definition: FakeCallbackHandlerWithChatStart
- **Line**: 283
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:283](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Methods**: `on_chat_model_start`

### Functions

#### `__deepcopy__`

- **Type**: function
- **Description**: Function: __deepcopy__
- **Line**: 429
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:429](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`, `memo`

#### `ignore_agent`

- **Type**: function
- **Description**: Whether to ignore agent callbacks.
- **Line**: 312
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:312](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `ignore_chain`

- **Type**: function
- **Description**: Whether to ignore chain callbacks.
- **Line**: 307
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:307](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `ignore_llm`

- **Type**: function
- **Description**: Whether to ignore LLM callbacks.
- **Line**: 302
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:302](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `ignore_retriever`

- **Type**: function
- **Description**: Whether to ignore retriever callbacks.
- **Line**: 138
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:138](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_agent_action`

- **Type**: function
- **Description**: Function: on_agent_action
- **Line**: 231
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:231](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_agent_action_common`

- **Type**: function
- **Description**: Function: on_agent_action_common
- **Line**: 91
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:91](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_agent_finish`

- **Type**: function
- **Description**: Function: on_agent_finish
- **Line**: 239
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:239](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_agent_finish_common`

- **Type**: function
- **Description**: Function: on_agent_finish_common
- **Line**: 95
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:95](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_end`

- **Type**: function
- **Description**: Function: on_chain_end
- **Line**: 191
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:191](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_end_common`

- **Type**: function
- **Description**: Function: on_chain_end_common
- **Line**: 73
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:73](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_error`

- **Type**: function
- **Description**: Function: on_chain_error
- **Line**: 199
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:199](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_error_common`

- **Type**: function
- **Description**: Function: on_chain_error_common
- **Line**: 77
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:77](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_start`

- **Type**: function
- **Description**: Function: on_chain_start
- **Line**: 183
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:183](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_start_common`

- **Type**: function
- **Description**: Function: on_chain_start_common
- **Line**: 69
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:69](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chat_model_start`

- **Type**: function
- **Description**: Function: on_chat_model_start
- **Line**: 285
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:285](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`, `serialized`, `messages`

#### `on_chat_model_start_common`

- **Type**: function
- **Description**: Function: on_chat_model_start_common
- **Line**: 99
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:99](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_end`

- **Type**: function
- **Description**: Function: on_llm_end
- **Line**: 159
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:159](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_end_common`

- **Type**: function
- **Description**: Function: on_llm_end_common
- **Line**: 55
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:55](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_error`

- **Type**: function
- **Description**: Function: on_llm_error
- **Line**: 167
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:167](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_error_common`

- **Type**: function
- **Description**: Function: on_llm_error_common
- **Line**: 59
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:59](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_new_token`

- **Type**: function
- **Description**: Function: on_llm_new_token
- **Line**: 151
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:151](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_new_token_common`

- **Type**: function
- **Description**: Function: on_llm_new_token_common
- **Line**: 63
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:63](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_start`

- **Type**: function
- **Description**: Function: on_llm_start
- **Line**: 143
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:143](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_start_common`

- **Type**: function
- **Description**: Function: on_llm_start_common
- **Line**: 51
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:51](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_end`

- **Type**: function
- **Description**: Function: on_retriever_end
- **Line**: 263
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:263](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_end_common`

- **Type**: function
- **Description**: Function: on_retriever_end_common
- **Line**: 110
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:110](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_error`

- **Type**: function
- **Description**: Function: on_retriever_error
- **Line**: 271
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:271](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_error_common`

- **Type**: function
- **Description**: Function: on_retriever_error_common
- **Line**: 114
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:114](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_start`

- **Type**: function
- **Description**: Function: on_retriever_start
- **Line**: 255
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:255](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_start_common`

- **Type**: function
- **Description**: Function: on_retriever_start_common
- **Line**: 106
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:106](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retry`

- **Type**: function
- **Description**: Function: on_retry
- **Line**: 175
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:175](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retry_common`

- **Type**: function
- **Description**: Function: on_retry_common
- **Line**: 66
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:66](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_text`

- **Type**: function
- **Description**: Function: on_text
- **Line**: 247
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:247](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_text_common`

- **Type**: function
- **Description**: Function: on_text_common
- **Line**: 103
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:103](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_end`

- **Type**: function
- **Description**: Function: on_tool_end
- **Line**: 215
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:215](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_end_common`

- **Type**: function
- **Description**: Function: on_tool_end_common
- **Line**: 84
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:84](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_error`

- **Type**: function
- **Description**: Function: on_tool_error
- **Line**: 223
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:223](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_error_common`

- **Type**: function
- **Description**: Function: on_tool_error_common
- **Line**: 88
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:88](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_start`

- **Type**: function
- **Description**: Function: on_tool_start
- **Line**: 207
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:207](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_start_common`

- **Type**: function
- **Description**: Function: on_tool_start_common
- **Line**: 80
- **Reference**: [libs/core/tests/unit_tests/fake/callbacks.py:80](../libs/core/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

### Imports

#### `itertools.chain`

- **Type**: import
- **Description**: Imported module or function: itertools.chain

#### `langchain_core.callbacks.base.AsyncCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.base.AsyncCallbackHandler

#### `langchain_core.callbacks.base.BaseCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.base.BaseCallbackHandler

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

#### `uuid.UUID`

- **Type**: import
- **Description**: Imported module or function: uuid.UUID

### Identifiers

#### `AsyncCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `Overriding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `agent_actions`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `agent_ends`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `chain_ends`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `chain_starts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `chat_model_starts`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `counters`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `debugging`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `easier`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `ends`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `equal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `errors`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `errors_args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `failing`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `fake_id`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `finer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `grained`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `handler`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `handlers`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `ignore_agent_`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `ignore_chain_`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `ignore_chat_model_`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `ignore_llm_`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py

#### `ignore_retriever_`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/fake/callbacks.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
