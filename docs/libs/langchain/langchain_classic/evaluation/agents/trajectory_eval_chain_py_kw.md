# Keywords: libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py`.

---

### Classs

#### `TrajectoryEval`

- **Type**: class
- **Description**: A named tuple containing the score and reasoning for a trajectory.
- **Line**: 40
- **Reference**: [libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py:40](../libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain_docs.md)
- **Methods**: 

#### `TrajectoryEvalChain`

- **Type**: class
- **Description**: A chain for evaluating ReAct style agents.

This chain is used to evaluate ReAct style agents by reasoning about
the sequence of actions taken and their outcomes.
Based on the paper "ReAct: Synergizin
- **Line**: 96
- **Reference**: [libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py:96](../libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain_docs.md)
- **Methods**: `requires_reference`, `_tools_description`, `get_agent_trajectory`, `_format_reference`, `from_llm`, `input_keys`, `output_keys`, `prep_inputs`, `_call`, `_evaluate_agent_trajectory`

#### `TrajectoryOutputParser`

- **Type**: class
- **Description**: Trajectory output parser.
- **Line**: 49
- **Reference**: [libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py:49](../libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain_docs.md)
- **Methods**: `_type`, `parse`

### Functions

#### `_call`

- **Type**: function
- **Description**: Run the chain and generate the output.

Args:
    inputs: The input values for the chain.
    run_manager: The callback manager for the chain run.

Returns:
    The output values of the chain.
- **Line**: 280
- **Reference**: [libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py:280](../libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_evaluate_agent_trajectory`

- **Type**: function
- **Description**: Evaluate a trajectory.

Args:
    prediction: The final predicted response.
    input: The input to the agent.
    agent_trajectory: The intermediate steps forming the agent trajectory.
    reference:
- **Line**: 329
- **Reference**: [libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py:329](../libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain_docs.md)
- **Arguments**: `self`

#### `_format_reference`

- **Type**: function
- **Description**: Format the reference text.

Args:
    reference: The reference text.

Returns:
    The formatted reference text.
- **Line**: 206
- **Reference**: [libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py:206](../libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain_docs.md)
- **Arguments**: `reference`

#### `_tools_description`

- **Type**: function
- **Description**: Get the description of the agent tools.

Returns:
    The description of the agent tools.
- **Line**: 164
- **Reference**: [libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py:164](../libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain_docs.md)
- **Arguments**: `self`

#### `_type`

- **Type**: function
- **Description**: Function: _type
- **Line**: 53
- **Reference**: [libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py:53](../libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Create a TrajectoryEvalChain object from a language model chain.

Args:
    llm: The language model chain.
    agent_tools: A list of tools available to the agent.
    output_parser : The output parse
- **Line**: 226
- **Reference**: [libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py:226](../libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain_docs.md)
- **Arguments**: `cls`, `llm`, `agent_tools`, `output_parser`

#### `get_agent_trajectory`

- **Type**: function
- **Description**: Get the agent trajectory as a formatted string.

Args:
    steps: The agent trajectory.

Returns:
    The formatted agent trajectory.
- **Line**: 181
- **Reference**: [libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py:181](../libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain_docs.md)
- **Arguments**: `steps`

#### `input_keys`

- **Type**: function
- **Description**: Get the input keys for the chain.

Returns:
    The input keys.
- **Line**: 258
- **Reference**: [libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py:258](../libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.evaluation.agents.trajectory_eval_prompt.EVAL_CHAT_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.agents.trajectory_eval_prompt.EVAL_CHAT_PROMPT

#### `langchain_classic.evaluation.agents.trajectory_eval_prompt.TOOL_FREE_EVAL_CHAT_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.agents.trajectory_eval_prompt.TOOL_FREE_EVAL_CHAT_PROMPT

#### `langchain_classic.evaluation.schema.AgentTrajectoryEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.AgentTrajectoryEvaluator

#### `langchain_classic.evaluation.schema.LLMEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.LLMEvalChain

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.manager.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManagerForChainRun

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.language_models.chat_models.BaseChatModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.chat_models.BaseChatModel

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

### Identifiers

#### `Acting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `AgentTrajectoryEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `AgentType`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Argentina`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `BaseChatModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `DEPRECATED`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Format`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `LLMEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Paris`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `ReAct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Reasoning`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Score`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Step`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Synergizing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `Trajectory`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/agents/trajectory_eval_chain.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
