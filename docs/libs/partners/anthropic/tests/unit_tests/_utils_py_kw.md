# Keywords: libs/partners/anthropic/tests/unit_tests/_utils.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/anthropic/tests/unit_tests/_utils.py`.

---

### Classs

#### `BaseFakeCallbackHandler`

- **Type**: class
- **Description**: Base fake callback handler for testing.
- **Line**: 11
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:11](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Methods**: 

#### `BaseFakeCallbackHandlerMixin`

- **Type**: class
- **Description**: Base fake callback handler mixin for testing.
- **Line**: 44
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:44](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Methods**: `on_llm_start_common`, `on_llm_end_common`, `on_llm_error_common`, `on_llm_new_token_common`, `on_retry_common`, `on_chain_start_common`, `on_chain_end_common`, `on_chain_error_common`, `on_tool_start_common`, `on_tool_end_common`

#### `FakeCallbackHandler`

- **Type**: class
- **Description**: Fake callback handler for testing.
- **Line**: 114
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:114](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Methods**: `ignore_llm`, `ignore_chain`, `ignore_agent`, `ignore_retriever`, `on_llm_start`, `on_llm_new_token`, `on_llm_end`, `on_llm_error`, `on_retry`, `on_chain_start`

### Functions

#### `__deepcopy__`

- **Type**: function
- **Description**: Function: __deepcopy__
- **Line**: 257
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:257](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`, `memo`

#### `ignore_agent`

- **Type**: function
- **Description**: Whether to ignore agent callbacks.
- **Line**: 128
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:128](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `ignore_chain`

- **Type**: function
- **Description**: Whether to ignore chain callbacks.
- **Line**: 123
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:123](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `ignore_llm`

- **Type**: function
- **Description**: Whether to ignore LLM callbacks.
- **Line**: 118
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:118](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `ignore_retriever`

- **Type**: function
- **Description**: Whether to ignore retriever callbacks.
- **Line**: 133
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:133](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_agent_action`

- **Type**: function
- **Description**: Function: on_agent_action
- **Line**: 214
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:214](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_agent_action_common`

- **Type**: function
- **Description**: Function: on_agent_action_common
- **Line**: 86
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:86](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_agent_finish`

- **Type**: function
- **Description**: Function: on_agent_finish
- **Line**: 221
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:221](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_agent_finish_common`

- **Type**: function
- **Description**: Function: on_agent_finish_common
- **Line**: 90
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:90](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_chain_end`

- **Type**: function
- **Description**: Function: on_chain_end
- **Line**: 179
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:179](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_chain_end_common`

- **Type**: function
- **Description**: Function: on_chain_end_common
- **Line**: 68
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:68](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_chain_error`

- **Type**: function
- **Description**: Function: on_chain_error
- **Line**: 186
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:186](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_chain_error_common`

- **Type**: function
- **Description**: Function: on_chain_error_common
- **Line**: 72
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:72](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_chain_start`

- **Type**: function
- **Description**: Function: on_chain_start
- **Line**: 172
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:172](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_chain_start_common`

- **Type**: function
- **Description**: Function: on_chain_start_common
- **Line**: 64
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:64](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_chat_model_start_common`

- **Type**: function
- **Description**: Function: on_chat_model_start_common
- **Line**: 94
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:94](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_llm_end`

- **Type**: function
- **Description**: Function: on_llm_end
- **Line**: 151
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:151](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_llm_end_common`

- **Type**: function
- **Description**: Function: on_llm_end_common
- **Line**: 51
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:51](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_llm_error`

- **Type**: function
- **Description**: Function: on_llm_error
- **Line**: 158
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:158](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_llm_error_common`

- **Type**: function
- **Description**: Function: on_llm_error_common
- **Line**: 55
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:55](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_llm_new_token`

- **Type**: function
- **Description**: Function: on_llm_new_token
- **Line**: 144
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:144](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_llm_new_token_common`

- **Type**: function
- **Description**: Function: on_llm_new_token_common
- **Line**: 58
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:58](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_llm_start`

- **Type**: function
- **Description**: Function: on_llm_start
- **Line**: 137
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:137](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_llm_start_common`

- **Type**: function
- **Description**: Function: on_llm_start_common
- **Line**: 47
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:47](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_retriever_end`

- **Type**: function
- **Description**: Function: on_retriever_end
- **Line**: 242
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:242](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_retriever_end_common`

- **Type**: function
- **Description**: Function: on_retriever_end_common
- **Line**: 105
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:105](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_retriever_error`

- **Type**: function
- **Description**: Function: on_retriever_error
- **Line**: 249
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:249](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_retriever_error_common`

- **Type**: function
- **Description**: Function: on_retriever_error_common
- **Line**: 109
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:109](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_retriever_start`

- **Type**: function
- **Description**: Function: on_retriever_start
- **Line**: 235
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:235](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_retriever_start_common`

- **Type**: function
- **Description**: Function: on_retriever_start_common
- **Line**: 101
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:101](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_retry`

- **Type**: function
- **Description**: Function: on_retry
- **Line**: 165
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:165](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_retry_common`

- **Type**: function
- **Description**: Function: on_retry_common
- **Line**: 61
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:61](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_text`

- **Type**: function
- **Description**: Function: on_text
- **Line**: 228
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:228](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_text_common`

- **Type**: function
- **Description**: Function: on_text_common
- **Line**: 98
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:98](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_tool_end`

- **Type**: function
- **Description**: Function: on_tool_end
- **Line**: 200
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:200](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_tool_end_common`

- **Type**: function
- **Description**: Function: on_tool_end_common
- **Line**: 79
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:79](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_tool_error`

- **Type**: function
- **Description**: Function: on_tool_error
- **Line**: 207
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:207](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_tool_error_common`

- **Type**: function
- **Description**: Function: on_tool_error_common
- **Line**: 83
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:83](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_tool_start`

- **Type**: function
- **Description**: Function: on_tool_start
- **Line**: 193
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:193](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

#### `on_tool_start_common`

- **Type**: function
- **Description**: Function: on_tool_start_common
- **Line**: 75
- **Reference**: [libs/partners/anthropic/tests/unit_tests/_utils.py:75](../libs/partners/anthropic/tests/unit_tests/_utils_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.callbacks.BaseCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.BaseCallbackHandler

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `BaseCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `Overriding`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `agent_actions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `agent_ends`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `allow`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `callback`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `chain_ends`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `chain_starts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `chat_model_starts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `counters`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `debugging`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `easier`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `ends`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `equal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `errors`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `failing`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `fake`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `fake_id`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `finer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `grained`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `handler`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `handlers`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `ignore_agent_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `ignore_chain_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `ignore_chat_model_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `ignore_llm_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `ignore_retriever_`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `llm_ends`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `llm_starts`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py

#### `llm_streams`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/anthropic/tests/unit_tests/_utils.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
