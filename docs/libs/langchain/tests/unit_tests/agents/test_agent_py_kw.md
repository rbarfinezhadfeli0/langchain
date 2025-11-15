# Keywords: libs/langchain/tests/unit_tests/agents/test_agent.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/agents/test_agent.py`.

---

### Classs

#### `FakeListLLM`

- **Type**: class
- **Description**: Fake LLM for testing that outputs elements of a list.
- **Line**: 46
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:46](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Methods**: `_call`, `get_num_tokens`, `_identifying_params`, `_llm_type`

### Functions

#### `_call`

- **Type**: function
- **Description**: Increment counter, and then return response in that index.
- **Line**: 53
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:53](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Arguments**: `self`, `prompt`, `stop`, `run_manager`

#### `_get_agent`

- **Type**: function
- **Description**: Get agent for testing.
- **Line**: 83
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:83](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Arguments**: 

#### `_identifying_params`

- **Type**: function
- **Description**: Function: _identifying_params
- **Line**: 74
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:74](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Arguments**: `self`

#### `_llm_type`

- **Type**: function
- **Description**: Return type of llm.
- **Line**: 78
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:78](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Arguments**: `self`

#### `_make_func_invocation`

- **Type**: function
- **Description**: Create an AIMessage that represents a function invocation.

Args:
    name: Name of the function to invoke.
    kwargs: Keyword arguments to pass to the function.

Returns:
    AIMessage that represen
- **Line**: 790
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:790](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Arguments**: `name`

#### `_make_tools_invocation`

- **Type**: function
- **Description**: Create an AIMessage that represents a tools invocation.

Args:
    name_to_arguments: A dictionary mapping tool names to an invocation.

Returns:
    AIMessage that represents a request to invoke a to
- **Line**: 995
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:995](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Arguments**: `name_to_arguments`

#### `_recursive_dump`

- **Type**: function
- **Description**: Recursively dump the object if encountering any pydantic models.
- **Line**: 811
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:811](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Arguments**: `obj`

#### `check_time`

- **Type**: function
- **Description**: Find the given pet.
- **Line**: 1047
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:1047](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Arguments**: 

#### `fake_parse`

- **Type**: function
- **Description**: A parser.
- **Line**: 685
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:685](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Arguments**: `_`

#### `find_pet`

- **Type**: function
- **Description**: Find the given pet.
- **Line**: 1039
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:1039](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Arguments**: `pet`

#### `get_num_tokens`

- **Type**: function
- **Description**: Return number of tokens in text.
- **Line**: 66
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent.py:66](../libs/langchain/tests/unit_tests/agents/test_agent_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `functools.reduce`

- **Type**: import
- **Description**: Imported module or function: functools.reduce

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `AIMessageChunk`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `AgentActionMessageLog`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `AgentStep`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `AgentType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Aggregate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `BadAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Batch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Begin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `CallbackManagerForLLMRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Fake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `FakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `FooBarBaz`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `FunctionMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `GenericFakeChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Increment`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Invoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Lookup`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Mock`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `OpenAIToolAgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `PERF401`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Recursively`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Response`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Results`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
