# Documentation: output_parser.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/react/output_parser.py`
- **Type**: .py
- **Size**: 1257 bytes
- **Lines**: 35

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

## Overview

This is a Python source file: `output_parser.py`

- Contains class definitions
- Contains function definitions
- Imports external modules

### Module Documentation

Output parser for the ReAct agent.

## Detailed Analysis

### Classes

#### `ReActOutputParser`
- Inherits from: `AgentOutputParser`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_output_parser.py` or `libs_langchain_langchain_classic_agents_react_output_parser_test.py`
