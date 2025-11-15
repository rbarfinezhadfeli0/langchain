# Documentation: libs/langchain/langchain_classic/agents/mrkl/base.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/agents/mrkl/base.py`
- **Type**: .py
- **Size**: 7095 bytes (6.93 KB)
- **Lines**: 217
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Attempt to implement MRKL systems as described in arxiv.org/pdf/2205.00445.pdf."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import Any, NamedTuple

from langchain_core._api import deprecated
from langchain_core.callbacks import BaseCallbackManager
from langchain_core.language_models import BaseLanguageModel
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import BaseTool, Tool
from langchain_core.tools.render import render_text_description
from pydantic import Field
from typing_extensions import override

from langchain_classic._api.deprecation import AGENT_DEPRECATION_WARNING
from langchain_classic.agents.agent import Agent, AgentExecutor, AgentOutputParser
from langchain_classic.agents.agent_types import AgentType
from langchain_classic.agents.mrkl.output_parser import MRKLOutputParser
from langchain_classic.agents.mrkl.prompt import FORMAT_INSTRUCTIONS, PREFIX, SUFFIX
from langchain_classic.agents.utils import validate_tools_single_input
from langchain_classic.chains import LLMChain


class ChainConfig(NamedTuple):
    """Configuration for a chain to use in MRKL system.

    Args:
        action_name: Name of the action.
        action: Action function to call.
        action_description: Description of the action.
    """

    action_name: str
    action: Callable
    action_description: str


@deprecated(
    "0.1.0",
    message=AGENT_DEPRECATION_WARNING,
    removal="1.0",
)
class ZeroShotAgent(Agent):
    """Agent for the MRKL chain.

    Args:
        output_parser: Output parser for the agent.
    """

    output_parser: AgentOutputParser = Field(default_factory=MRKLOutputParser)

    @classmethod
    @override
    def _get_default_output_parser(cls, **kwargs: Any) -> AgentOutputParser:
        return MRKLOutputParser()

    @property
    def _agent_type(self) -> str:
        """Return Identifier of agent type."""
        return AgentType.ZERO_SHOT_REACT_DESCRIPTION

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
    def create_prompt(
        cls,
        tools: Sequence[BaseTool],
        prefix: str = PREFIX,
        suffix: str = SUFFIX,
        format_instructions: str = FORMAT_INSTRUCTIONS,
        input_variables: list[str] | None = None,
    ) -> PromptTemplate:
        """Create prompt in the style of the zero shot agent.

        Args:
            tools: List of tools the agent will have access to, used to format the
                prompt.
            prefix: String to put before the list of tools.
            suffix: String to put after the list of tools.
            format_instructions: Instructions on how to use the tools.
            input_variables: List of input variables the final prompt will expect.


        Returns:
            A PromptTemplate with the template assembled from the pieces here.
        """
        tool_strings = render_text_description(list(tools))
        tool_names = ", ".join([tool.name for tool in tools])
        format_instructions = format_instructions.format(tool_names=tool_names)
        template = f"{prefix}\n\n{tool_strings}\n\n{format_instructions}\n\n{suffix}"
        if input_variables:
            return PromptTemplate(template=template, input_variables=input_variables)
        return PromptTemplate.from_template(template)

    @classmethod
    def from_llm_and_tools(
        cls,
        llm: BaseLanguageModel,
        tools: Sequence[BaseTool],
        callback_manager: BaseCallbackManager | None = None,
        output_parser: AgentOutputParser | None = None,
        prefix: str = PREFIX,
        suffix: str = SUFFIX,
        format_instructions: str = FORMAT_INSTRUCTIONS,
        input_variables: list[str] | None = None,
        **kwargs: Any,
    ) -> Agent:
        """Construct an agent from an LLM and tools.

        Args:
            llm: The LLM to use as the agent LLM.
            tools: The tools to use.
            callback_manager: The callback manager to use.
            output_parser: The output parser to use.
            prefix: The prefix to use.
            suffix: The suffix to use.
            format_instructions: The format instructions to use.
            input_variables: The input variables to use.
            kwargs: Additional parameters to pass to the agent.
        """
        cls._validate_tools(tools)
        prompt = cls.create_prompt(
            tools,
            prefix=prefix,
            suffix=suffix,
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

    @classmethod
    def _validate_tools(cls, tools: Sequence[BaseTool]) -> None:
        validate_tools_single_input(cls.__name__, tools)
        if len(tools) == 0:
            msg = (
                f"Got no tools for {cls.__name__}. At least one tool must be provided."
            )
            raise ValueError(msg)
        for tool in tools:
            if tool.description is None:
                msg = (  # type: ignore[unreachable]
                    f"Got a tool {tool.name} without a description. For this agent, "
                    f"a description must always be provided."
                )
                raise ValueError(msg)
        super()._validate_tools(tools)


@deprecated(
    "0.1.0",
    message=AGENT_DEPRECATION_WARNING,
    removal="1.0",
)
class MRKLChain(AgentExecutor):
    """Chain that implements the MRKL system."""

    @classmethod
    def from_chains(
        cls,
        llm: BaseLanguageModel,
        chains: list[ChainConfig],
        **kwargs: Any,
    ) -> AgentExecutor:
        """User-friendly way to initialize the MRKL chain.

        This is intended to be an easy way to get up and running with the
        MRKL chain.

        Args:
            llm: The LLM to use as the agent LLM.
            chains: The chains the MRKL system has access to.
            **kwargs: parameters to be passed to initialization.

        Returns:
            An initialized MRKL chain.
        """
        tools = [
            Tool(
                name=c.action_name,
                func=c.action,
                description=c.action_description,
            )
            for c in chains
        ]
        agent = ZeroShotAgent.from_llm_and_tools(llm, tools)
        return cls(agent=agent, tools=tools, **kwargs)

```

---

## High-Level Overview

**Module Description:**
Attempt to implement MRKL systems as described in arxiv.org/pdf/2205.00445.pdf.

**Summary:**
- **Imports**: 25 modules/functions imported
- **Classes**: 3 class definitions
- **Functions**: 8 function definitions

---

## Detailed Walkthrough

### Classes

#### `ChainConfig` (line 26)

Configuration for a chain to use in MRKL system.

Args:
    action_name: Name of the action.
    action: Action function to call.
    action_description: Description of the action.

#### `ZeroShotAgent` (line 45)

Agent for the MRKL chain.

Args:
    output_parser: Output parser for the agent.

**Methods**: `_get_default_output_parser`, `_agent_type`, `observation_prefix`, `llm_prefix`, `create_prompt`, `from_llm_and_tools`, `_validate_tools`

#### `MRKLChain` (line 184)

Chain that implements the MRKL system.

**Methods**: `from_chains`

### Functions

#### `_get_default_output_parser(cls)` (line 56)

#### `_agent_type(self)` (line 60)

Return Identifier of agent type.

#### `observation_prefix(self)` (line 65)

Prefix to append the observation with.

Returns:
    "Observation: "

#### `llm_prefix(self)` (line 74)

Prefix to append the llm call with.

Returns:
    "Thought: "

#### `create_prompt(cls, tools, prefix, suffix, format_instructions, input_variables)` (line 83)

Create prompt in the style of the zero shot agent.

Args:
    tools: List of tools the agent will have access to, used to format the
        prompt.
    prefix: String to put before the list of tools.
    suffix: String to put after the list of tools.
    format_instructions: Instructions on how to use the tools.
    input_variables: List of input variables the final prompt will expect.


Returns:
    A PromptTemplate with the template assembled from the pieces here.

#### `from_llm_and_tools(cls, llm, tools, callback_manager, output_parser, prefix, suffix, format_instructions, input_variables)` (line 114)

Construct an agent from an LLM and tools.

Args:
    llm: The LLM to use as the agent LLM.
    tools: The tools to use.
    callback_manager: The callback manager to use.
    output_parser: The output parser to use.
    prefix: The prefix to use.
    suffix: The suffix to use.
    format_instructions: The format instructions to use.
    input_variables: The input variables to use.
    kwargs: Additional parameters to pass to the agent.

#### `_validate_tools(cls, tools)` (line 162)

#### `from_chains(cls, llm, chains)` (line 188)

User-friendly way to initialize the MRKL chain.

This is intended to be an easy way to get up and running with the
MRKL chain.

Args:
    llm: The LLM to use as the agent LLM.
    chains: The chains the MRKL system has access to.
    **kwargs: parameters to be passed to initialization.

Returns:
    An initialized MRKL chain.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `collections.abc.Callable`
- `collections.abc.Sequence`
- `langchain_classic._api.deprecation.AGENT_DEPRECATION_WARNING`
- `langchain_classic.agents.agent.Agent`
- `langchain_classic.agents.agent.AgentExecutor`
- `langchain_classic.agents.agent.AgentOutputParser`
- `langchain_classic.agents.agent_types.AgentType`
- `langchain_classic.agents.mrkl.output_parser.MRKLOutputParser`
- `langchain_classic.agents.mrkl.prompt.FORMAT_INSTRUCTIONS`
- `langchain_classic.agents.mrkl.prompt.PREFIX`
- `langchain_classic.agents.mrkl.prompt.SUFFIX`
- `langchain_classic.agents.utils.validate_tools_single_input`
- `langchain_classic.chains.LLMChain`
- `langchain_core._api.deprecated`
- `langchain_core.callbacks.BaseCallbackManager`
- `langchain_core.language_models.BaseLanguageModel`
- `langchain_core.prompts.PromptTemplate`
- `langchain_core.tools.BaseTool`
- `langchain_core.tools.Tool`
- `langchain_core.tools.render.render_text_description`
- `pydantic.Field`
- `typing.Any`
- `typing.NamedTuple`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/agents/mrkl/base_test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
