# Keywords: libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py`.

---

### Classs

#### `OpenAIMultiFunctionsAgent`

- **Type**: class
- **Description**: Agent driven by OpenAIs function powered API.

Args:
    llm: This should be an instance of ChatOpenAI, specifically a model
        that supports using `functions`.
    tools: The tools this agent ha
- **Line**: 107
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py:107](../libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base_docs.md)
- **Methods**: `get_allowed_tools`, `_validate_prompt`, `input_keys`, `functions`, `plan`, `create_prompt`, `from_llm_and_tools`

### Functions

#### `_parse_ai_message`

- **Type**: function
- **Description**: Parse an AI message.
- **Line**: 38
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py:38](../libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base_docs.md)
- **Arguments**: `message`

#### `_validate_prompt`

- **Type**: function
- **Description**: Function: _validate_prompt
- **Line**: 128
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py:128](../libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base_docs.md)
- **Arguments**: `self`

#### `create_prompt`

- **Type**: function
- **Description**: Create prompt for this agent.

Args:
    system_message: Message to use as the system message that will be the
        first in the prompt.
    extra_prompt_messages: Prompt messages that will be plac
- **Line**: 267
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py:267](../libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base_docs.md)
- **Arguments**: `cls`, `system_message`, `extra_prompt_messages`

#### `from_llm_and_tools`

- **Type**: function
- **Description**: Construct an agent from an LLM and tools.

Args:
    llm: The language model to use.
    tools: A list of tools to use.
    callback_manager: The callback manager to use.
    extra_prompt_messages: Ex
- **Line**: 302
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py:302](../libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base_docs.md)
- **Arguments**: `cls`, `llm`, `tools`, `callback_manager`, `extra_prompt_messages`, `system_message`

#### `functions`

- **Type**: function
- **Description**: Get the functions for the agent.
- **Line**: 144
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py:144](../libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base_docs.md)
- **Arguments**: `self`

#### `get_allowed_tools`

- **Type**: function
- **Description**: Get allowed tools.
- **Line**: 123
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py:123](../libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base_docs.md)
- **Arguments**: `self`

#### `input_keys`

- **Type**: function
- **Description**: Get input keys. Input refers to user input here.
- **Line**: 139
- **Reference**: [libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py:139](../libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `json.JSONDecodeError`

- **Type**: import
- **Description**: Imported module or function: json.JSONDecodeError

#### `langchain_classic.agents.BaseMultiActionAgent`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.BaseMultiActionAgent

#### `langchain_classic.agents.format_scratchpad.openai_functions.format_to_openai_function_messages`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.agents.format_scratchpad.openai_functions.format_to_openai_function_messages

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.agents.AgentAction`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentAction

#### `langchain_core.agents.AgentActionMessageLog`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentActionMessageLog

#### `langchain_core.agents.AgentFinish`

- **Type**: import
- **Description**: Imported module or function: langchain_core.agents.AgentFinish

#### `langchain_core.callbacks.BaseCallbackManager`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.BaseCallbackManager

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.messages.AIMessage`

- **Type**: import
- **Description**: Imported module or function: langchain_core.messages.AIMessage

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

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

### Identifiers

#### `AIMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `APIs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Action`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Agent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `AgentAction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `AgentActionMessageLog`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `AgentFinish`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `BaseCallbackManager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `BaseMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `BaseMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `BaseMultiActionAgent`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Extra`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `HumanMessagePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Message`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `MessagesPlaceholder`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Module`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Open`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `OpenAIs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `Steps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py

#### `SystemMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/agents/openai_functions_multi_agent/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
