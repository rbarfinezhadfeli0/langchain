# File Documentation: libs/langchain/langchain_classic/agents/conversational/output_parser.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/conversational/output_parser.py`
- **Filename**: `output_parser.py`
- **Extension**: `.py`
- **Size**: 1,625 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/conversational/output_parser.py`.

## Original Source

```py
import re

from langchain_core.agents import AgentAction, AgentFinish
from langchain_core.exceptions import OutputParserException

from langchain_classic.agents.agent import AgentOutputParser
from langchain_classic.agents.conversational.prompt import FORMAT_INSTRUCTIONS


class ConvoOutputParser(AgentOutputParser):
    """Output parser for the conversational agent."""

    ai_prefix: str = "AI"
    """Prefix to use before AI output."""

    format_instructions: str = FORMAT_INSTRUCTIONS
    """Default formatting instructions"""

    def get_format_instructions(self) -> str:
        """Returns formatting instructions for the given output parser."""
        return self.format_instructions

    def parse(self, text: str) -> AgentAction | AgentFinish:
        """Parse the output from the agent into an AgentAction or AgentFinish object.

        Args:
            text: The text to parse.

        Returns:
            An AgentAction or AgentFinish object.
        """
        if f"{self.ai_prefix}:" in text:
            return AgentFinish(
                {"output": text.split(f"{self.ai_prefix}:")[-1].strip()},
                text,
            )
        regex = r"Action: (.*?)[\n]*Action Input: ([\s\S]*)"
        match = re.search(regex, text, re.DOTALL)
        if not match:
            msg = f"Could not parse LLM output: `{text}`"
            raise OutputParserException(msg)
        action = match.group(1)
        action_input = match.group(2)
        return AgentAction(action.strip(), action_input.strip(" ").strip('"'), text)

    @property
    def _type(self) -> str:
        return "conversational"

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/conversational/output_parser.py`

This file contains 49 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `re`
- `langchain_core.agents import AgentAction, AgentFinish`
- `langchain_core.exceptions import OutputParserException`
- `langchain_classic.agents.agent import AgentOutputParser`
- `langchain_classic.agents.conversational.prompt import FORMAT_INSTRUCTIONS`

#### Classes

This file defines the following classes:

- `ConvoOutputParser`

#### Documentation

This file contains 5 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/conversational/output_parser.py](../../../../../libs/langchain/langchain_classic/agents/conversational/output_parser.py)
- **Keyword Index**: [output_parser.py_kw.md](./output_parser.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

