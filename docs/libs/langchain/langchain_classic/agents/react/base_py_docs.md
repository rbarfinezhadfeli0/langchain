# Documentation: libs/langchain/langchain_classic/agents/react/base.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/agents/react/base.py`
- **Type**: .py
- **Size**: 6321 bytes (6.17 KB)
- **Lines**: 190
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Chain that implements the ReAct paper from https://arxiv.org/pdf/2210.03629.pdf."""

from __future__ import annotations

from collections.abc import Sequence
from typing import TYPE_CHECKING, Any

from langchain_core._api import deprecated
from langchain_core.documents import Document
from langchain_core.language_models import BaseLanguageModel
from langchain_core.prompts import BasePromptTemplate
from langchain_core.tools import BaseTool, Tool
from pydantic import Field
from typing_extensions import override

from langchain_classic._api.deprecation import AGENT_DEPRECATION_WARNING
from langchain_classic.agents.agent import Agent, AgentExecutor, AgentOutputParser
from langchain_classic.agents.agent_types import AgentType
from langchain_classic.agents.react.output_parser import ReActOutputParser
from langchain_classic.agents.react.textworld_prompt import TEXTWORLD_PROMPT
from langchain_classic.agents.react.wiki_prompt import WIKI_PROMPT
from langchain_classic.agents.utils import validate_tools_single_input

if TYPE_CHECKING:
    from langchain_community.docstore.base import Docstore


_LOOKUP_AND_SEARCH_TOOLS = {"Lookup", "Search"}


@deprecated(
    "0.1.0",
    message=AGENT_DEPRECATION_WARNING,
    removal="1.0",
)
class ReActDocstoreAgent(Agent):
    """Agent for the ReAct chain."""

    output_parser: AgentOutputParser = Field(default_factory=ReActOutputParser)

    @classmethod
    @override
    def _get_default_output_parser(cls, **kwargs: Any) -> AgentOutputParser:
        return ReActOutputParser()

    @property
    def _agent_type(self) -> str:
        """Return Identifier of an agent type."""
        return AgentType.REACT_DOCSTORE

    @classmethod
    @override
    def create_prompt(cls, tools: Sequence[BaseTool]) -> BasePromptTemplate:
        """Return default prompt."""
        return WIKI_PROMPT

    @classmethod
    def _validate_tools(cls, tools: Sequence[BaseTool]) -> None:
        validate_tools_single_input(cls.__name__, tools)
        super()._validate_tools(tools)
        if len(tools) != len(_LOOKUP_AND_SEARCH_TOOLS):
            msg = f"Exactly two tools must be specified, but got {tools}"
            raise ValueError(msg)
        tool_names = {tool.name for tool in tools}
        if tool_names != _LOOKUP_AND_SEARCH_TOOLS:
            msg = f"Tool names should be Lookup and Search, got {tool_names}"
            raise ValueError(msg)

    @property
    def observation_prefix(self) -> str:
        """Prefix to append the observation with."""
        return "Observation: "

    @property
    def _stop(self) -> list[str]:
        return ["\nObservation:"]

    @property
    def llm_prefix(self) -> str:
        """Prefix to append the LLM call with."""
        return "Thought:"


@deprecated(
    "0.1.0",
    message=AGENT_DEPRECATION_WARNING,
    removal="1.0",
)
class DocstoreExplorer:
    """Class to assist with exploration of a document store."""

    def __init__(self, docstore: Docstore):
        """Initialize with a docstore, and set initial document to None."""
        self.docstore = docstore
        self.document: Document | None = None
        self.lookup_str = ""
        self.lookup_index = 0

    def search(self, term: str) -> str:
        """Search for a term in the docstore, and if found save."""
        result = self.docstore.search(term)
        if isinstance(result, Document):
            self.document = result
            return self._summary
        self.document = None
        return result

    def lookup(self, term: str) -> str:
        """Lookup a term in document (if saved)."""
        if self.document is None:
            msg = "Cannot lookup without a successful search first"
            raise ValueError(msg)
        if term.lower() != self.lookup_str:
            self.lookup_str = term.lower()
            self.lookup_index = 0
        else:
            self.lookup_index += 1
        lookups = [p for p in self._paragraphs if self.lookup_str in p.lower()]
        if len(lookups) == 0:
            return "No Results"
        if self.lookup_index >= len(lookups):
            return "No More Results"
        result_prefix = f"(Result {self.lookup_index + 1}/{len(lookups)})"
        return f"{result_prefix} {lookups[self.lookup_index]}"

    @property
    def _summary(self) -> str:
        return self._paragraphs[0]

    @property
    def _paragraphs(self) -> list[str]:
        if self.document is None:
            msg = "Cannot get paragraphs without a document"
            raise ValueError(msg)
        return self.document.page_content.split("\n\n")


@deprecated(
    "0.1.0",
    message=AGENT_DEPRECATION_WARNING,
    removal="1.0",
)
class ReActTextWorldAgent(ReActDocstoreAgent):
    """Agent for the ReAct TextWorld chain."""

    @classmethod
    @override
    def create_prompt(cls, tools: Sequence[BaseTool]) -> BasePromptTemplate:
        """Return default prompt."""
        return TEXTWORLD_PROMPT

    @classmethod
    def _validate_tools(cls, tools: Sequence[BaseTool]) -> None:
        validate_tools_single_input(cls.__name__, tools)
        super()._validate_tools(tools)
        if len(tools) != 1:
            msg = f"Exactly one tool must be specified, but got {tools}"
            raise ValueError(msg)
        tool_names = {tool.name for tool in tools}
        if tool_names != {"Play"}:
            msg = f"Tool name should be Play, got {tool_names}"
            raise ValueError(msg)


@deprecated(
    "0.1.0",
    message=AGENT_DEPRECATION_WARNING,
    removal="1.0",
)
class ReActChain(AgentExecutor):
    """[Deprecated] Chain that implements the ReAct paper."""

    def __init__(self, llm: BaseLanguageModel, docstore: Docstore, **kwargs: Any):
        """Initialize with the LLM and a docstore."""
        docstore_explorer = DocstoreExplorer(docstore)
        tools = [
            Tool(
                name="Search",
                func=docstore_explorer.search,
                description="Search for a term in the docstore.",
            ),
            Tool(
                name="Lookup",
                func=docstore_explorer.lookup,
                description="Lookup a term in the docstore.",
            ),
        ]
        agent = ReActDocstoreAgent.from_llm_and_tools(llm, tools)
        super().__init__(agent=agent, tools=tools, **kwargs)

```

---

## High-Level Overview

**Module Description:**
Chain that implements the ReAct paper from https://arxiv.org/pdf/2210.03629.pdf.

**Summary:**
- **Imports**: 22 modules/functions imported
- **Classes**: 4 class definitions
- **Functions**: 15 function definitions

---

## Detailed Walkthrough

### Classes

#### `ReActDocstoreAgent` (line 36)

Agent for the ReAct chain.

**Methods**: `_get_default_output_parser`, `_agent_type`, `create_prompt`, `_validate_tools`, `observation_prefix`, `_stop`, `llm_prefix`

#### `DocstoreExplorer` (line 89)

Class to assist with exploration of a document store.

**Methods**: `__init__`, `search`, `lookup`, `_summary`, `_paragraphs`

#### `ReActTextWorldAgent` (line 143)

Agent for the ReAct TextWorld chain.

**Methods**: `create_prompt`, `_validate_tools`

#### `ReActChain` (line 170)

[Deprecated] Chain that implements the ReAct paper.

**Methods**: `__init__`

### Functions

#### `_get_default_output_parser(cls)` (line 43)

#### `_agent_type(self)` (line 47)

Return Identifier of an agent type.

#### `create_prompt(cls, tools)` (line 53)

Return default prompt.

#### `_validate_tools(cls, tools)` (line 58)

#### `observation_prefix(self)` (line 70)

Prefix to append the observation with.

#### `_stop(self)` (line 75)

#### `llm_prefix(self)` (line 79)

Prefix to append the LLM call with.

#### `__init__(self, docstore)` (line 92)

Initialize with a docstore, and set initial document to None.

#### `search(self, term)` (line 99)

Search for a term in the docstore, and if found save.

#### `lookup(self, term)` (line 108)

Lookup a term in document (if saved).

#### `_summary(self)` (line 127)

#### `_paragraphs(self)` (line 131)

#### `create_prompt(cls, tools)` (line 148)

Return default prompt.

#### `_validate_tools(cls, tools)` (line 153)

#### `__init__(self, llm, docstore)` (line 173)

Initialize with the LLM and a docstore.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `collections.abc.Sequence`
- `langchain_classic._api.deprecation.AGENT_DEPRECATION_WARNING`
- `langchain_classic.agents.agent.Agent`
- `langchain_classic.agents.agent.AgentExecutor`
- `langchain_classic.agents.agent.AgentOutputParser`
- `langchain_classic.agents.agent_types.AgentType`
- `langchain_classic.agents.react.output_parser.ReActOutputParser`
- `langchain_classic.agents.react.textworld_prompt.TEXTWORLD_PROMPT`
- `langchain_classic.agents.react.wiki_prompt.WIKI_PROMPT`
- `langchain_classic.agents.utils.validate_tools_single_input`
- `langchain_community.docstore.base.Docstore`
- `langchain_core._api.deprecated`
- `langchain_core.documents.Document`
- `langchain_core.language_models.BaseLanguageModel`
- `langchain_core.prompts.BasePromptTemplate`
- `langchain_core.tools.BaseTool`
- `langchain_core.tools.Tool`
- `pydantic.Field`
- `typing.Any`
- `typing.TYPE_CHECKING`
- `typing_extensions.override`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/agents/react/base_test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
