# Documentation: libs/langchain/langchain_classic/agents/conversational_chat/base.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/agents/conversational_chat/base.py`
- **Type**: .py
- **Size**: 6325 bytes (6.18 KB)
- **Lines**: 182
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""An agent designed to hold a conversation in addition to using tools."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from langchain_core._api import deprecated
from langchain_core.agents import AgentAction
from langchain_core.callbacks import BaseCallbackManager
from langchain_core.language_models import BaseLanguageModel
from langchain_core.messages import AIMessage, BaseMessage, HumanMessage
from langchain_core.output_parsers import BaseOutputParser
from langchain_core.prompts import BasePromptTemplate
from langchain_core.prompts.chat import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    MessagesPlaceholder,
    SystemMessagePromptTemplate,
)
from langchain_core.tools import BaseTool
from pydantic import Field
from typing_extensions import override

from langchain_classic.agents.agent import Agent, AgentOutputParser
from langchain_classic.agents.conversational_chat.output_parser import ConvoOutputParser
from langchain_classic.agents.conversational_chat.prompt import (
    PREFIX,
    SUFFIX,
    TEMPLATE_TOOL_RESPONSE,
)
from langchain_classic.agents.utils import validate_tools_single_input
from langchain_classic.chains import LLMChain


@deprecated("0.1.0", alternative="create_json_chat_agent", removal="1.0")
class ConversationalChatAgent(Agent):
    """An agent designed to hold a conversation in addition to using tools."""

    output_parser: AgentOutputParser = Field(default_factory=ConvoOutputParser)
    """Output parser for the agent."""
    template_tool_response: str = TEMPLATE_TOOL_RESPONSE
    """Template for the tool response."""

    @classmethod
    @override
    def _get_default_output_parser(cls, **kwargs: Any) -> AgentOutputParser:
        return ConvoOutputParser()

    @property
    def _agent_type(self) -> str:
        raise NotImplementedError

    @property
    def observation_prefix(self) -> str:
        """Prefix to append the observation with.

        Returns:
            "Observation: "
        """
        return "Observation: "

    @property
    def llm_prefix(self) -> str:
        """Prefix to append the llm call with.

        Returns:
            "Thought: "
        """
        return "Thought:"

    @classmethod
    def _validate_tools(cls, tools: Sequence[BaseTool]) -> None:
        super()._validate_tools(tools)
        validate_tools_single_input(cls.__name__, tools)

    @classmethod
    def create_prompt(
        cls,
        tools: Sequence[BaseTool],
        system_message: str = PREFIX,
        human_message: str = SUFFIX,
        input_variables: list[str] | None = None,
        output_parser: BaseOutputParser | None = None,
    ) -> BasePromptTemplate:
        """Create a prompt for the agent.

        Args:
            tools: The tools to use.
            system_message: The `SystemMessage` to use.
            human_message: The `HumanMessage` to use.
            input_variables: The input variables to use.
            output_parser: The output parser to use.

        Returns:
            A `PromptTemplate`.
        """
        tool_strings = "\n".join(
            [f"> {tool.name}: {tool.description}" for tool in tools],
        )
        tool_names = ", ".join([tool.name for tool in tools])
        _output_parser = output_parser or cls._get_default_output_parser()
        format_instructions = human_message.format(
            format_instructions=_output_parser.get_format_instructions(),
        )
        final_prompt = format_instructions.format(
            tool_names=tool_names,
            tools=tool_strings,
        )
        if input_variables is None:
            input_variables = ["input", "chat_history", "agent_scratchpad"]
        messages = [
            SystemMessagePromptTemplate.from_template(system_message),
            MessagesPlaceholder(variable_name="chat_history"),
            HumanMessagePromptTemplate.from_template(final_prompt),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ]
        return ChatPromptTemplate(input_variables=input_variables, messages=messages)

    def _construct_scratchpad(
        self,
        intermediate_steps: list[tuple[AgentAction, str]],
    ) -> list[BaseMessage]:
        """Construct the scratchpad that lets the agent continue its thought process."""
        thoughts: list[BaseMessage] = []
        for action, observation in intermediate_steps:
            thoughts.append(AIMessage(content=action.log))
            human_message = HumanMessage(
                content=self.template_tool_response.format(observation=observation),
            )
            thoughts.append(human_message)
        return thoughts

    @classmethod
    def from_llm_and_tools(
        cls,
        llm: BaseLanguageModel,
        tools: Sequence[BaseTool],
        callback_manager: BaseCallbackManager | None = None,
        output_parser: AgentOutputParser | None = None,
        system_message: str = PREFIX,
        human_message: str = SUFFIX,
        input_variables: list[str] | None = None,
        **kwargs: Any,
    ) -> Agent:
        """Construct an agent from an LLM and tools.

        Args:
            llm: The language model to use.
            tools: A list of tools to use.
            callback_manager: The callback manager to use.
            output_parser: The output parser to use.
            system_message: The `SystemMessage` to use.
            human_message: The `HumanMessage` to use.
            input_variables: The input variables to use.
            **kwargs: Any additional arguments.

        Returns:
            An agent.
        """
        cls._validate_tools(tools)
        _output_parser = output_parser or cls._get_default_output_parser()
        prompt = cls.create_prompt(
            tools,
            system_message=system_message,
            human_message=human_message,
            input_variables=input_variables,
            output_parser=_output_parser,
        )
        llm_chain = LLMChain(
            llm=llm,
            prompt=prompt,
            callback_manager=callback_manager,
        )
        tool_names = [tool.name for tool in tools]
        return cls(
            llm_chain=llm_chain,
            allowed_tools=tool_names,
            output_parser=_output_parser,
            **kwargs,
        )

```

---

## High-Level Overview

**Module Description:**
An agent designed to hold a conversation in addition to using tools.

**Summary:**
- **Imports**: 27 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 8 function definitions

---

## Detailed Walkthrough

### Classes

#### `ConversationalChatAgent` (line 37)

An agent designed to hold a conversation in addition to using tools.

**Methods**: `_get_default_output_parser`, `_agent_type`, `observation_prefix`, `llm_prefix`, `_validate_tools`, `create_prompt`, `_construct_scratchpad`, `from_llm_and_tools`

### Functions

#### `_get_default_output_parser(cls)` (line 47)

#### `_agent_type(self)` (line 51)

#### `observation_prefix(self)` (line 55)

Prefix to append the observation with.

Returns:
    "Observation: "

#### `llm_prefix(self)` (line 64)

Prefix to append the llm call with.

Returns:
    "Thought: "

#### `_validate_tools(cls, tools)` (line 73)

#### `create_prompt(cls, tools, system_message, human_message, input_variables, output_parser)` (line 78)

Create a prompt for the agent.

Args:
    tools: The tools to use.
    system_message: The `SystemMessage` to use.
    human_message: The `HumanMessage` to use.
    input_variables: The input variables to use.
    output_parser: The output parser to use.

Returns:
    A `PromptTemplate`.

#### `_construct_scratchpad(self, intermediate_steps)` (line 120)

Construct the scratchpad that lets the agent continue its thought process.

#### `from_llm_and_tools(cls, llm, tools, callback_manager, output_parser, system_message, human_message, input_variables)` (line 135)

Construct an agent from an LLM and tools.

Args:
    llm: The language model to use.
    tools: A list of tools to use.
    callback_manager: The callback manager to use.
    output_parser: The output parser to use.
    system_message: The `SystemMessage` to use.
    human_message: The `HumanMessage` to use.
    input_variables: The input variables to use.
    **kwargs: Any additional arguments.

Returns:
    An agent.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `collections.abc.Sequence`
- `langchain_classic.agents.agent.Agent`
- `langchain_classic.agents.agent.AgentOutputParser`
- `langchain_classic.agents.conversational_chat.output_parser.ConvoOutputParser`
- `langchain_classic.agents.conversational_chat.prompt.PREFIX`
- `langchain_classic.agents.conversational_chat.prompt.SUFFIX`
- `langchain_classic.agents.conversational_chat.prompt.TEMPLATE_TOOL_RESPONSE`
- `langchain_classic.agents.utils.validate_tools_single_input`
- `langchain_classic.chains.LLMChain`
- `langchain_core._api.deprecated`
- `langchain_core.agents.AgentAction`
- `langchain_core.callbacks.BaseCallbackManager`
- `langchain_core.language_models.BaseLanguageModel`
- `langchain_core.messages.AIMessage`
- `langchain_core.messages.BaseMessage`
- `langchain_core.messages.HumanMessage`
- `langchain_core.output_parsers.BaseOutputParser`
- `langchain_core.prompts.BasePromptTemplate`
- `langchain_core.prompts.chat.ChatPromptTemplate`
- `langchain_core.prompts.chat.HumanMessagePromptTemplate`
- `langchain_core.prompts.chat.MessagesPlaceholder`
- `langchain_core.prompts.chat.SystemMessagePromptTemplate`
- `langchain_core.tools.BaseTool`
- `pydantic.Field`
- `typing.Any`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/agents/conversational_chat/base_test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
