# Documentation: libs/langchain/langchain_classic/agents/chat/base.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/agents/chat/base.py`
- **Type**: .py
- **Size**: 6244 bytes (6.10 KB)
- **Lines**: 179
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from collections.abc import Sequence
from typing import Any

from langchain_core._api import deprecated
from langchain_core.agents import AgentAction
from langchain_core.callbacks import BaseCallbackManager
from langchain_core.language_models import BaseLanguageModel
from langchain_core.prompts import BasePromptTemplate
from langchain_core.prompts.chat import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate,
)
from langchain_core.tools import BaseTool
from pydantic import Field
from typing_extensions import override

from langchain_classic._api.deprecation import AGENT_DEPRECATION_WARNING
from langchain_classic.agents.agent import Agent, AgentOutputParser
from langchain_classic.agents.chat.output_parser import ChatOutputParser
from langchain_classic.agents.chat.prompt import (
    FORMAT_INSTRUCTIONS,
    HUMAN_MESSAGE,
    SYSTEM_MESSAGE_PREFIX,
    SYSTEM_MESSAGE_SUFFIX,
)
from langchain_classic.agents.utils import validate_tools_single_input
from langchain_classic.chains.llm import LLMChain


@deprecated(
    "0.1.0",
    message=AGENT_DEPRECATION_WARNING,
    removal="1.0",
)
class ChatAgent(Agent):
    """Chat Agent."""

    output_parser: AgentOutputParser = Field(default_factory=ChatOutputParser)
    """Output parser for the agent."""

    @property
    def observation_prefix(self) -> str:
        """Prefix to append the observation with."""
        return "Observation: "

    @property
    def llm_prefix(self) -> str:
        """Prefix to append the llm call with."""
        return "Thought:"

    def _construct_scratchpad(
        self,
        intermediate_steps: list[tuple[AgentAction, str]],
    ) -> str:
        agent_scratchpad = super()._construct_scratchpad(intermediate_steps)
        if not isinstance(agent_scratchpad, str):
            msg = "agent_scratchpad should be of type string."
            raise ValueError(msg)  # noqa: TRY004
        if agent_scratchpad:
            return (
                f"This was your previous work "
                f"(but I haven't seen any of it! I only see what "
                f"you return as final answer):\n{agent_scratchpad}"
            )
        return agent_scratchpad

    @classmethod
    @override
    def _get_default_output_parser(cls, **kwargs: Any) -> AgentOutputParser:
        return ChatOutputParser()

    @classmethod
    def _validate_tools(cls, tools: Sequence[BaseTool]) -> None:
        super()._validate_tools(tools)
        validate_tools_single_input(class_name=cls.__name__, tools=tools)

    @property
    def _stop(self) -> list[str]:
        return ["Observation:"]

    @classmethod
    def create_prompt(
        cls,
        tools: Sequence[BaseTool],
        system_message_prefix: str = SYSTEM_MESSAGE_PREFIX,
        system_message_suffix: str = SYSTEM_MESSAGE_SUFFIX,
        human_message: str = HUMAN_MESSAGE,
        format_instructions: str = FORMAT_INSTRUCTIONS,
        input_variables: list[str] | None = None,
    ) -> BasePromptTemplate:
        """Create a prompt from a list of tools.

        Args:
            tools: A list of tools.
            system_message_prefix: The system message prefix.
            system_message_suffix: The system message suffix.
            human_message: The `HumanMessage`.
            format_instructions: The format instructions.
            input_variables: The input variables.

        Returns:
            A prompt template.
        """
        tool_strings = "\n".join([f"{tool.name}: {tool.description}" for tool in tools])
        tool_names = ", ".join([tool.name for tool in tools])
        format_instructions = format_instructions.format(tool_names=tool_names)
        template = (
            f"{system_message_prefix}\n\n"
            f"{tool_strings}\n\n"
            f"{format_instructions}\n\n"
            f"{system_message_suffix}"
        )
        messages = [
            SystemMessagePromptTemplate.from_template(template),
            HumanMessagePromptTemplate.from_template(human_message),
        ]
        if input_variables is None:
            input_variables = ["input", "agent_scratchpad"]
        return ChatPromptTemplate(input_variables=input_variables, messages=messages)

    @classmethod
    def from_llm_and_tools(
        cls,
        llm: BaseLanguageModel,
        tools: Sequence[BaseTool],
        callback_manager: BaseCallbackManager | None = None,
        output_parser: AgentOutputParser | None = None,
        system_message_prefix: str = SYSTEM_MESSAGE_PREFIX,
        system_message_suffix: str = SYSTEM_MESSAGE_SUFFIX,
        human_message: str = HUMAN_MESSAGE,
        format_instructions: str = FORMAT_INSTRUCTIONS,
        input_variables: list[str] | None = None,
        **kwargs: Any,
    ) -> Agent:
        """Construct an agent from an LLM and tools.

        Args:
            llm: The language model.
            tools: A list of tools.
            callback_manager: The callback manager.
            output_parser: The output parser.
            system_message_prefix: The system message prefix.
            system_message_suffix: The system message suffix.
            human_message: The `HumanMessage`.
            format_instructions: The format instructions.
            input_variables: The input variables.
            kwargs: Additional keyword arguments.

        Returns:
            An agent.
        """
        cls._validate_tools(tools)
        prompt = cls.create_prompt(
            tools,
            system_message_prefix=system_message_prefix,
            system_message_suffix=system_message_suffix,
            human_message=human_message,
            format_instructions=format_instructions,
            input_variables=input_variables,
        )
        llm_chain = LLMChain(
            llm=llm,
            prompt=prompt,
            callback_manager=callback_manager,
        )
        tool_names = [tool.name for tool in tools]
        _output_parser = output_parser or cls._get_default_output_parser()
        return cls(
            llm_chain=llm_chain,
            allowed_tools=tool_names,
            output_parser=_output_parser,
            **kwargs,
        )

    @property
    def _agent_type(self) -> str:
        raise ValueError

```

---

## High-Level Overview

**Module Description:**
Chat Agent.

**Summary:**
- **Imports**: 23 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 9 function definitions

---

## Detailed Walkthrough

### Classes

#### `ChatAgent` (line 36)

Chat Agent.

**Methods**: `observation_prefix`, `llm_prefix`, `_construct_scratchpad`, `_get_default_output_parser`, `_validate_tools`, `_stop`, `create_prompt`, `from_llm_and_tools`, `_agent_type`

### Functions

#### `observation_prefix(self)` (line 43)

Prefix to append the observation with.

#### `llm_prefix(self)` (line 48)

Prefix to append the llm call with.

#### `_construct_scratchpad(self, intermediate_steps)` (line 52)

#### `_get_default_output_parser(cls)` (line 70)

#### `_validate_tools(cls, tools)` (line 74)

#### `_stop(self)` (line 79)

#### `create_prompt(cls, tools, system_message_prefix, system_message_suffix, human_message, format_instructions, input_variables)` (line 83)

Create a prompt from a list of tools.

Args:
    tools: A list of tools.
    system_message_prefix: The system message prefix.
    system_message_suffix: The system message suffix.
    human_message: The `HumanMessage`.
    format_instructions: The format instructions.
    input_variables: The input variables.

Returns:
    A prompt template.

#### `from_llm_and_tools(cls, llm, tools, callback_manager, output_parser, system_message_prefix, system_message_suffix, human_message, format_instructions, input_variables)` (line 123)

Construct an agent from an LLM and tools.

Args:
    llm: The language model.
    tools: A list of tools.
    callback_manager: The callback manager.
    output_parser: The output parser.
    system_message_prefix: The system message prefix.
    system_message_suffix: The system message suffix.
    human_message: The `HumanMessage`.
    format_instructions: The format instructions.
    input_variables: The input variables.
    kwargs: Additional keyword arguments.

Returns:
    An agent.

#### `_agent_type(self)` (line 177)

### Dependencies

**Imported modules:**
- `collections.abc.Sequence`
- `langchain_classic._api.deprecation.AGENT_DEPRECATION_WARNING`
- `langchain_classic.agents.agent.Agent`
- `langchain_classic.agents.agent.AgentOutputParser`
- `langchain_classic.agents.chat.output_parser.ChatOutputParser`
- `langchain_classic.agents.chat.prompt.FORMAT_INSTRUCTIONS`
- `langchain_classic.agents.chat.prompt.HUMAN_MESSAGE`
- `langchain_classic.agents.chat.prompt.SYSTEM_MESSAGE_PREFIX`
- `langchain_classic.agents.chat.prompt.SYSTEM_MESSAGE_SUFFIX`
- `langchain_classic.agents.utils.validate_tools_single_input`
- `langchain_classic.chains.llm.LLMChain`
- `langchain_core._api.deprecated`
- `langchain_core.agents.AgentAction`
- `langchain_core.callbacks.BaseCallbackManager`
- `langchain_core.language_models.BaseLanguageModel`
- `langchain_core.prompts.BasePromptTemplate`
- `langchain_core.prompts.chat.ChatPromptTemplate`
- `langchain_core.prompts.chat.HumanMessagePromptTemplate`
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

Look for tests in: `libs/langchain/langchain_classic/agents/chat/base_test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
