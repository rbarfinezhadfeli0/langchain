# Keywords: libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/openai_functions_agent/base.py`.

---

### Classs

#### `OpenAIFunctionsAgent`

- **Type**: class
- **Description**: An Agent driven by OpenAIs function powered API.

Args:
    llm: This should be an instance of `ChatOpenAI`, specifically a model
        that supports using `functions`.
    tools: The tools this age
- **Line**: 39
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/base.py:39](../libs/langchain/langchain_classic/agents/openai_functions_agent/base_docs.md)
- **Methods**: `get_allowed_tools`, `validate_prompt`, `input_keys`, `functions`, `plan`, `return_stopped_response`, `create_prompt`, `from_llm_and_tools`

### Functions

#### `create_openai_functions_agent`

- **Type**: function
- **Description**: Create an agent that uses OpenAI function calling.

Args:
    llm: LLM to use as the agent. Should work with OpenAI function calling,
        so either be an OpenAI model that supports that or a wrapp
- **Line**: 287
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/base.py:287](../libs/langchain/langchain_classic/agents/openai_functions_agent/base_docs.md)
- **Arguments**: `llm`, `tools`, `prompt`

#### `create_prompt`

- **Type**: function
- **Description**: Create prompt for this agent.

Args:
    system_message: Message to use as the system message that will be the
        first in the prompt.
    extra_prompt_messages: Prompt messages that will be plac
- **Line**: 214
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/base.py:214](../libs/langchain/langchain_classic/agents/openai_functions_agent/base_docs.md)
- **Arguments**: `cls`, `system_message`, `extra_prompt_messages`

#### `from_llm_and_tools`

- **Type**: function
- **Description**: Construct an agent from an LLM and tools.

Args:
    llm: The LLM to use as the agent.
    tools: The tools to use.
    callback_manager: The callback manager to use.
    extra_prompt_messages: Extra 
- **Line**: 249
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/base.py:249](../libs/langchain/langchain_classic/agents/openai_functions_agent/base_docs.md)
- **Arguments**: `cls`, `llm`, `tools`, `callback_manager`, `extra_prompt_messages`, `system_message`

#### `functions`

- **Type**: function
- **Description**: Get functions.
- **Line**: 92
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/base.py:92](../libs/langchain/langchain_classic/agents/openai_functions_agent/base_docs.md)
- **Arguments**: `self`

#### `get_allowed_tools`

- **Type**: function
- **Description**: Get allowed tools.
- **Line**: 60
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/base.py:60](../libs/langchain/langchain_classic/agents/openai_functions_agent/base_docs.md)
- **Arguments**: `self`

#### `input_keys`

- **Type**: function
- **Description**: Get input keys. Input refers to user input here.
- **Line**: 87
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_agent/base.py:87](../libs/langchain/langchain_classic/agents/openai_functions_agent/base_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_classic.agents.BaseSingleActionAgent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.BaseSingleActionAgent

#### `langchain_classic.agents.format_scratchpad.openai_functions.format_to_openai_function_messages`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.format_scratchpad.openai_functions.format_to_openai_function_messages

#### `langchain_classic.agents.output_parsers.openai_functions.OpenAIFunctionsAgentOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.output_parsers.openai_functions.OpenAIFunctionsAgentOutputParser

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

#### `langchain_core.callbacks.BaseCallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.BaseCallbackManager

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.messages.BaseMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.BaseMessage

#### `langchain_core.messages.SystemMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.SystemMessage

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.chat.ChatPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.ChatPromptTemplate

#### `langchain_core.prompts.chat.HumanMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.HumanMessagePromptTemplate

#### `langchain_core.prompts.chat.MessagesPlaceholder`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.chat.MessagesPlaceholder

#### `langchain_core.prompts.message.BaseMessagePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.message.BaseMessagePromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnablePassthrough`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnablePassthrough

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_core.utils.function_calling.convert_to_openai_function`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.function_calling.convert_to_openai_function

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `APIs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `AgentExecutor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `BaseMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `BaseSingleActionAgent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Creating`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Extra`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `HumanMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `HumanMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Intermediate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Module`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `OpenAIFunctionsAgentOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `OpenAIs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_agent/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
