# File Documentation: libs/langchain/langchain_classic/agents/output_parsers/__init__.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/output_parsers/__init__.py`
- **Filename**: `__init__.py`
- **Extension**: `.py`
- **Size**: 1,430 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/output_parsers/__init__.py`.

## Original Source

```py
"""Parsing utils to go from string to AgentAction or Agent Finish.

AgentAction means that an action should be taken.
This contains the name of the tool to use, the input to pass to that tool,
and a `log` variable (which contains a log of the agent's thinking).

AgentFinish means that a response should be given.
This contains a `return_values` dictionary. This usually contains a
single `output` key, but can be extended to contain more.
This also contains a `log` variable (which contains a log of the agent's thinking).
"""

from langchain_classic.agents.output_parsers.json import JSONAgentOutputParser
from langchain_classic.agents.output_parsers.openai_functions import (
    OpenAIFunctionsAgentOutputParser,
)
from langchain_classic.agents.output_parsers.react_json_single_input import (
    ReActJsonSingleInputOutputParser,
)
from langchain_classic.agents.output_parsers.react_single_input import (
    ReActSingleInputOutputParser,
)
from langchain_classic.agents.output_parsers.self_ask import SelfAskOutputParser
from langchain_classic.agents.output_parsers.tools import ToolsAgentOutputParser
from langchain_classic.agents.output_parsers.xml import XMLAgentOutputParser

__all__ = [
    "JSONAgentOutputParser",
    "OpenAIFunctionsAgentOutputParser",
    "ReActJsonSingleInputOutputParser",
    "ReActSingleInputOutputParser",
    "SelfAskOutputParser",
    "ToolsAgentOutputParser",
    "XMLAgentOutputParser",
]

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/output_parsers/__init__.py`

This file contains 36 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.agents.output_parsers.json import JSONAgentOutputParser`
- `langchain_classic.agents.output_parsers.openai_functions import (`
- `langchain_classic.agents.output_parsers.react_json_single_input import (`
- `langchain_classic.agents.output_parsers.react_single_input import (`
- `langchain_classic.agents.output_parsers.self_ask import SelfAskOutputParser`
- `langchain_classic.agents.output_parsers.tools import ToolsAgentOutputParser`
- `langchain_classic.agents.output_parsers.xml import XMLAgentOutputParser`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/output_parsers/__init__.py](../../../../../libs/langchain/langchain_classic/agents/output_parsers/__init__.py)
- **Keyword Index**: [__init__.py_kw.md](./__init__.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

