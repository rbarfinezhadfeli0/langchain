# Keywords: libs/langchain/langchain_classic/agents/agent.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/agent.py`.

---

### Classs

#### `Agent`

- **Type**: class
- **Description**: Agent that calls the language model and deciding the action.

This is driven by a LLMChain. The prompt in the LLMChain MUST include
a variable called "agent_scratchpad" where the agent can put its
int
- **Line**: 704
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:704](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Methods**: `dict`, `get_allowed_tools`, `return_values`, `_stop`, `_construct_scratchpad`, `plan`, `get_full_inputs`, `input_keys`, `validate_prompt`, `observation_prefix`

#### `AgentExecutor`

- **Type**: class
- **Description**: Agent that is using tools.
- **Line**: 1012
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:1012](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Methods**: `from_agent_and_tools`, `validate_tools`, `validate_runnable_agent`, `_action_agent`, `save`, `save_agent`, `iter`, `input_keys`, `output_keys`, `lookup_tool`

#### `AgentOutputParser`

- **Type**: class
- **Description**: Base class for parsing agent output into agent action/finish.
- **Line**: 361
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:361](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Methods**: `parse`

#### `BaseMultiActionAgent`

- **Type**: class
- **Description**: Base Multi Action Agent class.
- **Line**: 221
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:221](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Methods**: `return_values`, `get_allowed_tools`, `plan`, `input_keys`, `return_stopped_response`, `_agent_type`, `dict`, `save`, `tool_run_logging_kwargs`

#### `BaseSingleActionAgent`

- **Type**: class
- **Description**: Base Single Action Agent class.
- **Line**: 55
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:55](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Methods**: `return_values`, `get_allowed_tools`, `plan`, `input_keys`, `return_stopped_response`, `from_llm_and_tools`, `_agent_type`, `dict`, `save`, `tool_run_logging_kwargs`

#### `ExceptionTool`

- **Type**: class
- **Description**: Tool that just returns the query.
- **Line**: 983
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:983](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Methods**: `_run`

#### `LLMSingleActionAgent`

- **Type**: class
- **Description**: Base class for single action agents.
- **Line**: 615
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:615](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Methods**: `input_keys`, `dict`, `plan`, `tool_run_logging_kwargs`

#### `MultiActionAgentOutputParser`

- **Type**: class
- **Description**: Base class for parsing agent output into agent actions/finish.

This is used for agents that can return multiple actions.
- **Line**: 369
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:369](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Methods**: `parse`

#### `RunnableAgent`

- **Type**: class
- **Description**: Agent powered by Runnables.
- **Line**: 389
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:389](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Methods**: `return_values`, `input_keys`, `plan`

#### `RunnableMultiActionAgent`

- **Type**: class
- **Description**: Agent powered by Runnables.
- **Line**: 497
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:497](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Methods**: `return_values`, `input_keys`, `plan`

### Functions

#### `_action_agent`

- **Type**: function
- **Description**: Type cast self.agent.

If the `agent` attribute is a Runnable, it will be converted one of
RunnableAgentType in the validate_runnable_agent root_validator.

To support instantiating with a Runnable, h
- **Line**: 1147
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:1147](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`

#### `_agent_type`

- **Type**: function
- **Description**: Return Identifier of an agent type.
- **Line**: 306
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:306](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`

#### `_call`

- **Type**: function
- **Description**: Run text through and get agent response.
- **Line**: 1570
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:1570](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_construct_scratchpad`

- **Type**: function
- **Description**: Construct the scratchpad that lets the agent continue its thought process.
- **Line**: 742
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:742](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`, `intermediate_steps`

#### `_consume_next_step`

- **Type**: function
- **Description**: Function: _consume_next_step
- **Line**: 1270
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:1270](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`, `values`

#### `_get_default_output_parser`

- **Type**: function
- **Description**: Get default output parser for this class.
- **Line**: 881
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:881](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `cls`

#### `_get_tool_return`

- **Type**: function
- **Description**: Check if the tool is a returning tool.
- **Line**: 1697
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:1697](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`, `next_step_output`

#### `_iter_next_step`

- **Type**: function
- **Description**: Take a single step in the thought-action-observation loop.

Override this to take control of how the agent makes and acts on choices.
- **Line**: 1301
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:1301](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`, `name_to_tool_map`, `color_mapping`, `inputs`, `intermediate_steps`, `run_manager`

#### `_perform_agent_action`

- **Type**: function
- **Description**: Function: _perform_agent_action
- **Line**: 1380
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:1380](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`, `name_to_tool_map`, `color_mapping`, `agent_action`, `run_manager`

#### `_prepare_intermediate_steps`

- **Type**: function
- **Description**: Function: _prepare_intermediate_steps
- **Line**: 1718
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:1718](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`, `intermediate_steps`

#### `_return`

- **Type**: function
- **Description**: Function: _return
- **Line**: 1240
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:1240](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`, `output`, `intermediate_steps`, `run_manager`

#### `_run`

- **Type**: function
- **Description**: Function: _run
- **Line**: 992
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:992](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`, `query`, `run_manager`

#### `_should_continue`

- **Type**: function
- **Description**: Function: _should_continue
- **Line**: 1235
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:1235](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`, `iterations`, `time_elapsed`

#### `_stop`

- **Type**: function
- **Description**: Function: _stop
- **Line**: 736
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:736](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`

#### `_take_next_step`

- **Type**: function
- **Description**: Function: _take_next_step
- **Line**: 1281
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:1281](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `self`, `name_to_tool_map`, `color_mapping`, `inputs`, `intermediate_steps`, `run_manager`

#### `_validate_tools`

- **Type**: function
- **Description**: Validate that appropriate tools are passed in.

Args:
    tools: Tools to use.
- **Line**: 872
- **Reference**: [libs/langchain/langchain_classic/agents/agent.py:872](../libs/langchain/langchain_classic/agents/agent_docs.md)
- **Arguments**: `cls`, `tools`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `abc.abstractmethod`

- **Type**: import
- **Description**: Imported module or function: abc.abstractmethod

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

### Identifiers

#### `ARG002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Actions`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Addable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `AddableDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Adding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `AgentExecutorIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `AgentStep`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `AgentType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `AsyncCallbackManagerForToolRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `AsyncIterator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Because`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Callback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `CallbackManagerForToolRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Config`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Either`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Enables`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Executors`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/agent.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
