# Keywords: libs/partners/openai/tests/unit_tests/fake/callbacks.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/openai/tests/unit_tests/fake/callbacks.py`.

---

### Classs

#### `BaseFakeCallbackHandler`

- **Type**: class
- **Description**: Base fake callback handler for testing.
- **Line**: 14
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:14](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Methods**: 

#### `BaseFakeCallbackHandlerMixin`

- **Type**: class
- **Description**: Base fake callback handler mixin for testing.
- **Line**: 48
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:48](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Methods**: `on_llm_start_common`, `on_llm_end_common`, `on_llm_error_common`, `on_llm_new_token_common`, `on_retry_common`, `on_chain_start_common`, `on_chain_end_common`, `on_chain_error_common`, `on_tool_start_common`, `on_tool_end_common`

#### `FakeAsyncCallbackHandler`

- **Type**: class
- **Description**: Fake async callback handler for testing.
- **Line**: 211
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:211](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Methods**: `ignore_llm`, `ignore_chain`, `ignore_agent`, `__deepcopy__`

#### `FakeCallbackHandler`

- **Type**: class
- **Description**: Fake callback handler for testing.
- **Line**: 119
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:119](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Methods**: `ignore_llm`, `ignore_chain`, `ignore_agent`, `ignore_retriever`, `on_llm_start`, `on_llm_new_token`, `on_llm_end`, `on_llm_error`, `on_retry`, `on_chain_start`

#### `FakeCallbackHandlerWithChatStart`

- **Type**: class
- **Description**: Class definition: FakeCallbackHandlerWithChatStart
- **Line**: 197
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:197](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Methods**: `on_chat_model_start`

### Functions

#### `__deepcopy__`

- **Type**: function
- **Description**: Function: __deepcopy__
- **Line**: 271
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:271](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`, `memo`

#### `ignore_agent`

- **Type**: function
- **Description**: Whether to ignore agent callbacks.
- **Line**: 225
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:225](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `ignore_chain`

- **Type**: function
- **Description**: Whether to ignore chain callbacks.
- **Line**: 220
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:220](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `ignore_llm`

- **Type**: function
- **Description**: Whether to ignore LLM callbacks.
- **Line**: 215
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:215](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `ignore_retriever`

- **Type**: function
- **Description**: Whether to ignore retriever callbacks.
- **Line**: 138
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:138](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_agent_action`

- **Type**: function
- **Description**: Function: on_agent_action
- **Line**: 175
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:175](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_agent_action_common`

- **Type**: function
- **Description**: Function: on_agent_action_common
- **Line**: 91
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:91](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_agent_finish`

- **Type**: function
- **Description**: Function: on_agent_finish
- **Line**: 178
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:178](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_agent_finish_common`

- **Type**: function
- **Description**: Function: on_agent_finish_common
- **Line**: 95
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:95](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_end`

- **Type**: function
- **Description**: Function: on_chain_end
- **Line**: 160
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:160](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_end_common`

- **Type**: function
- **Description**: Function: on_chain_end_common
- **Line**: 73
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:73](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_error`

- **Type**: function
- **Description**: Function: on_chain_error
- **Line**: 163
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:163](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_error_common`

- **Type**: function
- **Description**: Function: on_chain_error_common
- **Line**: 77
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:77](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_start`

- **Type**: function
- **Description**: Function: on_chain_start
- **Line**: 157
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:157](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chain_start_common`

- **Type**: function
- **Description**: Function: on_chain_start_common
- **Line**: 69
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:69](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_chat_model_start`

- **Type**: function
- **Description**: Function: on_chat_model_start
- **Line**: 198
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:198](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`, `serialized`, `messages`

#### `on_chat_model_start_common`

- **Type**: function
- **Description**: Function: on_chat_model_start_common
- **Line**: 99
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:99](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_end`

- **Type**: function
- **Description**: Function: on_llm_end
- **Line**: 148
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:148](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_end_common`

- **Type**: function
- **Description**: Function: on_llm_end_common
- **Line**: 55
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:55](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_error`

- **Type**: function
- **Description**: Function: on_llm_error
- **Line**: 151
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:151](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_error_common`

- **Type**: function
- **Description**: Function: on_llm_error_common
- **Line**: 59
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:59](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_new_token`

- **Type**: function
- **Description**: Function: on_llm_new_token
- **Line**: 145
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:145](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_new_token_common`

- **Type**: function
- **Description**: Function: on_llm_new_token_common
- **Line**: 63
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:63](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_start`

- **Type**: function
- **Description**: Function: on_llm_start
- **Line**: 142
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:142](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_llm_start_common`

- **Type**: function
- **Description**: Function: on_llm_start_common
- **Line**: 51
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:51](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_end`

- **Type**: function
- **Description**: Function: on_retriever_end
- **Line**: 187
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:187](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_end_common`

- **Type**: function
- **Description**: Function: on_retriever_end_common
- **Line**: 110
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:110](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_error`

- **Type**: function
- **Description**: Function: on_retriever_error
- **Line**: 190
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:190](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_error_common`

- **Type**: function
- **Description**: Function: on_retriever_error_common
- **Line**: 114
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:114](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_start`

- **Type**: function
- **Description**: Function: on_retriever_start
- **Line**: 184
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:184](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retriever_start_common`

- **Type**: function
- **Description**: Function: on_retriever_start_common
- **Line**: 106
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:106](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retry`

- **Type**: function
- **Description**: Function: on_retry
- **Line**: 154
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:154](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_retry_common`

- **Type**: function
- **Description**: Function: on_retry_common
- **Line**: 66
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:66](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_text`

- **Type**: function
- **Description**: Function: on_text
- **Line**: 181
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:181](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_text_common`

- **Type**: function
- **Description**: Function: on_text_common
- **Line**: 103
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:103](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_end`

- **Type**: function
- **Description**: Function: on_tool_end
- **Line**: 169
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:169](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_end_common`

- **Type**: function
- **Description**: Function: on_tool_end_common
- **Line**: 84
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:84](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_error`

- **Type**: function
- **Description**: Function: on_tool_error
- **Line**: 172
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:172](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_error_common`

- **Type**: function
- **Description**: Function: on_tool_error_common
- **Line**: 88
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:88](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_start`

- **Type**: function
- **Description**: Function: on_tool_start
- **Line**: 166
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:166](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

#### `on_tool_start_common`

- **Type**: function
- **Description**: Function: on_tool_start_common
- **Line**: 80
- **Reference**: [libs/partners/openai/tests/unit_tests/fake/callbacks.py:80](../libs/partners/openai/tests/unit_tests/fake/callbacks_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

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

#### `uuid.UUID`

- **Type**: import
- **Description**: Imported module or function: uuid.UUID

### Identifiers

#### `AsyncCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `agent_actions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `agent_ends`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `chain_ends`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `chain_starts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `chat_model_starts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `counters`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `debugging`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `easier`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `ends`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `equal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `errors`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `errors_args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `failing`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `fake_id`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `finer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `grained`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `handler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `handlers`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `ignore_agent_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `ignore_chain_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `ignore_chat_model_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py

#### `ignore_llm_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/openai/tests/unit_tests/fake/callbacks.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
