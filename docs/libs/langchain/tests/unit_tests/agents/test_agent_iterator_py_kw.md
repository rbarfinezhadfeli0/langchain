# Keywords: libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/unit_tests/agents/test_agent_iterator.py`.

---

### Classs

#### `CustomAgentExecutorIterator`

- **Type**: class
- **Description**: Class definition: CustomAgentExecutorIterator
- **Line**: 344
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:344](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Methods**: `_should_continue`

### Functions

#### `_should_continue`

- **Type**: function
- **Description**: Function: _should_continue
- **Line**: 345
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:345](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Arguments**: `self`

#### `test_agent_iterator_bad_action`

- **Type**: function
- **Description**: Test react chain iterator when bad action given.
- **Line**: 19
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:19](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Arguments**: 

#### `test_agent_iterator_custom_stopping_condition`

- **Type**: function
- **Description**: Test AgentExecutorIterator with a custom stopping condition.
- **Line**: 340
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:340](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Arguments**: 

#### `test_agent_iterator_empty_input`

- **Type**: function
- **Description**: Test AgentExecutorIterator with empty input.
- **Line**: 329
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:329](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Arguments**: 

#### `test_agent_iterator_failing_tool`

- **Type**: function
- **Description**: Test AgentExecutorIterator with a tool that raises an exception.
- **Line**: 355
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:355](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Arguments**: 

#### `test_agent_iterator_manual_run_id`

- **Type**: function
- **Description**: Test react chain iterator with manually specified run_id.
- **Line**: 252
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:252](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Arguments**: 

#### `test_agent_iterator_output_structure`

- **Type**: function
- **Description**: Test the output structure of AgentExecutorIterator.
- **Line**: 298
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:298](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Arguments**: 

#### `test_agent_iterator_properties_and_setters`

- **Type**: function
- **Description**: Test properties and setters of AgentExecutorIterator.
- **Line**: 226
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:226](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Arguments**: 

#### `test_agent_iterator_reset`

- **Type**: function
- **Description**: Test reset functionality of AgentExecutorIterator.
- **Line**: 274
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:274](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Arguments**: 

#### `test_agent_iterator_stopped_early`

- **Type**: function
- **Description**: Test react chain iterator when stopped early.

Test react chain iterator when max iterations or
max execution time is exceeded.
- **Line**: 30
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:30](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Arguments**: 

#### `test_agent_iterator_with_callbacks`

- **Type**: function
- **Description**: Test react chain iterator with callbacks by setting verbose globally.
- **Line**: 93
- **Reference**: [libs/langchain/tests/unit_tests/agents/test_agent_iterator.py:93](../libs/langchain/tests/unit_tests/agents/test_agent_iterator_docs.md)
- **Arguments**: 

### Imports

#### `langchain_classic.agents.AgentExecutor`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.AgentExecutor

#### `langchain_classic.agents.AgentExecutorIterator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.AgentExecutorIterator

#### `langchain_classic.agents.AgentType`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.AgentType

#### `langchain_classic.agents.initialize_agent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.initialize_agent

#### `langchain_classic.schema.RUN_KEY`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.schema.RUN_KEY

#### `langchain_core.language_models.FakeListLLM`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.FakeListLLM

#### `langchain_core.tools.Tool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.Tool

#### `langchain_core.tracers.context.collect_runs`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tracers.context.collect_runs

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `tests.unit_tests.agents.test_agent._get_agent`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.agents.test_agent._get_agent

#### `tests.unit_tests.callbacks.fake_callback_handler.FakeCallbackHandler`

- **Type**: import
- **Description**: Imported module or function: tests.unit_tests.callbacks.fake_callback_handler.FakeCallbackHandler

#### `uuid.UUID`

- **Type**: import
- **Description**: Imported module or function: uuid.UUID

### Identifiers

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `AgentExecutorIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `AgentType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `BadAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `FailingTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `FakeCallbackHandler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `FakeListLLM`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Lookup`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `NOTE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Perform`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Reset`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `UUID`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Unexpected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `Useful`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `ZeroDivisionError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `_get_agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `a567`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `again`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `agent_async_iter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `agent_executor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `agent_iter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `agents`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `astream`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `async_`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `bad_action_name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `cache`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `chain_ends`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py

#### `chain_starts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/unit_tests/agents/test_agent_iterator.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
