# Keywords: libs/langchain/tests/unit_tests/agents/test_agent_async.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/agents/test_agent_async.py`.

---

### Classs

#### `FakeListLLM`

- **Type**: class
- **Description**: Fake LLM for testing that outputs elements of a list.
- **Line**: 17
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_async.py:17](../libs/langchain/tests/unit_tests/agents/test_agent_async_docs.md)
- **Methods**: `_call`, `get_num_tokens`, `_identifying_params`, `_llm_type`

### Functions

#### `_call`

- **Type**: function
- **Description**: Increment counter, and then return response in that index.
- **Line**: 24
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_async.py:24](../libs/langchain/tests/unit_tests/agents/test_agent_async_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `_get_agent`

- **Type**: function
- **Description**: Get agent for testing.
- **Line**: 54
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_async.py:54](../libs/langchain/tests/unit_tests/agents/test_agent_async_docs.md)
- **Arguments**: 

#### `_identifying_params`

- **Type**: function
- **Description**: Function: _identifying_params
- **Line**: 45
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_async.py:45](../libs/langchain/tests/unit_tests/agents/test_agent_async_docs.md)
- **Arguments**: `self`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of llm.
- **Line**: 49
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_async.py:49](../libs/langchain/tests/unit_tests/agents/test_agent_async_docs.md)
- **Arguments**: `self`

#### `get_num_tokens`

- **Type**: function
- **Description**: Return number of tokens in text.
- **Line**: 37
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_async.py:37](../libs/langchain/tests/unit_tests/agents/test_agent_async_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `langchain_classic.agents.AgentExecutor`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.AgentExecutor

#### `langchain_classic.agents.AgentType`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.AgentType

#### `langchain_classic.agents.initialize_agent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.initialize_agent

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentStep`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentStep

#### `langchain_core.callbacks.manager.CallbackManagerForLLMRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManagerForLLMRun

#### `langchain_core.language_models.llms.LLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.llms.LLM

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

#### `langchain_core.messages.HumanMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.HumanMessage

#### `langchain_core.runnables.utils.add`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.utils.add

#### `langchain_core.tools.Tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.Tool

#### `tests.unit_tests.callbacks.fake_callback_handler.FakeCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.callbacks.fake_callback_handler.FakeCallbackHandler

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `AgentStep`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `AgentType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `BadAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `FakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `FooBarBaz`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Increment`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Lookup`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Mock`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Results`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Unit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `Useful`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `_acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `_action_intput`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `acall`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `actions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `again`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `arun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `bad_action_name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `cache`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py

#### `chain_ends`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_async.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
