# Keywords: libs/langchain/langchain_classic/agents/react/agent.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/react/agent.py`.

---

### Functions

#### `create_react_agent`

- **Type**: function
- **Description**: Create an agent that uses ReAct prompting.

Based on paper "ReAct: Synergizing Reasoning and Acting in Language Models"
(https://arxiv.org/abs/2210.03629)

!!! warning
   This implementation is based 
- **Line**: 16
- **Reference**: [libs/langchain/langchain_classic/agents/react/agent.py:16](../libs/langchain/langchain_classic/agents/react/agent_docs.md)
- **Arguments**: `llm`, `tools`, `prompt`, `output_parser`, `tools_renderer`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.agents.AgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.AgentOutputParser

#### `langchain_classic.agents.format_scratchpad.format_log_to_str`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.format_scratchpad.format_log_to_str

#### `langchain_classic.agents.output_parsers.ReActSingleInputOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.output_parsers.ReActSingleInputOutputParser

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnablePassthrough`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnablePassthrough

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_core.tools.render.ToolsRenderer`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.render.ToolsRenderer

#### `langchain_core.tools.render.render_text_description`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.render.render_text_description

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Acting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `AgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Based`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Begin`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Human`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `LangGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Language`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Models`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Notice`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Observation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Question`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `ReAct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `ReActSingleInputOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Reasoning`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Synergizing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Thought`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `Tools`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `ToolsRenderer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/react/agent.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
