# File Documentation: libs/langchain/langchain_classic/agents/output_parsers/self_ask.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/agents/output_parsers/self_ask.py`
- **Filename**: `self_ask.py`
- **Extension**: `.py`
- **Size**: 1,626 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/agents/output_parsers/self_ask.py`.

## Original Source

```py
from collections.abc import Sequence

from langchain_core.agents import AgentAction, AgentFinish
from langchain_core.exceptions import OutputParserException
from typing_extensions import override

from langchain_classic.agents.agent import AgentOutputParser


class SelfAskOutputParser(AgentOutputParser):
    """Parses self-ask style LLM calls.

    Expects output to be in one of two formats.

    If the output signals that an action should be taken,
    should be in the below format. This will result in an AgentAction
    being returned.

    ```
    Thoughts go here...
    Follow up: what is the temperature in SF?
    ```

    If the output signals that a final answer should be given,
    should be in the below format. This will result in an AgentFinish
    being returned.

    ```
    Thoughts go here...
    So the final answer is: The temperature is 100 degrees
    ```

    """

    followups: Sequence[str] = ("Follow up:", "Followup:")
    finish_string: str = "So the final answer is: "

    @override
    def parse(self, text: str) -> AgentAction | AgentFinish:
        last_line = text.split("\n")[-1]
        if not any(follow in last_line for follow in self.followups):
            if self.finish_string not in last_line:
                msg = f"Could not parse output: {text}"
                raise OutputParserException(msg)
            return AgentFinish({"output": last_line[len(self.finish_string) :]}, text)

        after_colon = text.split(":")[-1].strip()
        return AgentAction("Intermediate Answer", after_colon, text)

    @property
    def _type(self) -> str:
        return "self_ask"

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/agents/output_parsers/self_ask.py`

This file contains 53 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `collections.abc import Sequence`
- `langchain_core.agents import AgentAction, AgentFinish`
- `langchain_core.exceptions import OutputParserException`
- `typing_extensions import override`
- `langchain_classic.agents.agent import AgentOutputParser`

#### Classes

This file defines the following classes:

- `SelfAskOutputParser`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/agents/output_parsers/self_ask.py](../../../../../libs/langchain/langchain_classic/agents/output_parsers/self_ask.py)
- **Keyword Index**: [self_ask.py_kw.md](./self_ask.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

