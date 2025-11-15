# File Documentation: libs/langchain/langchain_classic/agents/react/output_parser.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/react/output_parser.py`
- **Filename**: `output_parser.py`
- **Extension**: `.py`
- **Size**: 1,257 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/react/output_parser.py`.

## Original Source

```py
import re

from langchain_core.agents import AgentAction, AgentFinish
from langchain_core.exceptions import OutputParserException
from typing_extensions import override

from langchain_classic.agents.agent import AgentOutputParser


class ReActOutputParser(AgentOutputParser):
    """Output parser for the ReAct agent."""

    @override
    def parse(self, text: str) -> AgentAction | AgentFinish:
        action_prefix = "Action: "
        if not text.strip().split("\n")[-1].startswith(action_prefix):
            msg = f"Could not parse LLM Output: {text}"
            raise OutputParserException(msg)
        action_block = text.strip().split("\n")[-1]

        action_str = action_block[len(action_prefix) :]
        # Parse out the action and the directive.
        re_matches = re.search(r"(.*?)\[(.*?)\]", action_str)
        if re_matches is None:
            msg = f"Could not parse action directive: {action_str}"
            raise OutputParserException(msg)
        action, action_input = re_matches.group(1), re_matches.group(2)
        if action == "Finish":
            return AgentFinish({"output": action_input}, text)
        return AgentAction(action, action_input, text)

    @property
    def _type(self) -> str:
        return "react"

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/react/output_parser.py`

This file contains 35 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `re`
- `langchain_core.agents import AgentAction, AgentFinish`
- `langchain_core.exceptions import OutputParserException`
- `typing_extensions import override`
- `langchain_classic.agents.agent import AgentOutputParser`

#### Classes

This file defines the following classes:

- `ReActOutputParser`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/react/output_parser.py](../../../../../libs/langchain/langchain_classic/agents/react/output_parser.py)
- **Keyword Index**: [output_parser.py_kw.md](./output_parser.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

