# File Documentation: libs/langchain/langchain_classic/chains/flare/prompts.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/flare/prompts.py`
- **Filename**: `prompts.py`
- **Extension**: `.py`
- **Size**: 1,498 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/flare/prompts.py`.

## Original Source

```py
from langchain_core.output_parsers import BaseOutputParser
from langchain_core.prompts import PromptTemplate
from typing_extensions import override


class FinishedOutputParser(BaseOutputParser[tuple[str, bool]]):
    """Output parser that checks if the output is finished."""

    finished_value: str = "FINISHED"
    """Value that indicates the output is finished."""

    @override
    def parse(self, text: str) -> tuple[str, bool]:
        cleaned = text.strip()
        finished = self.finished_value in cleaned
        return cleaned.replace(self.finished_value, ""), finished


PROMPT_TEMPLATE = """\
Respond to the user message using any relevant context. \
If context is provided, you should ground your answer in that context. \
Once you're done responding return FINISHED.

>>> CONTEXT: {context}
>>> USER INPUT: {user_input}
>>> RESPONSE: {response}\
"""

PROMPT = PromptTemplate(
    template=PROMPT_TEMPLATE,
    input_variables=["user_input", "context", "response"],
)


QUESTION_GENERATOR_PROMPT_TEMPLATE = """\
Given a user input and an existing partial response as context, \
ask a question to which the answer is the given term/entity/phrase:

>>> USER INPUT: {user_input}
>>> EXISTING PARTIAL RESPONSE: {current_response}

The question to which the answer is the term/entity/phrase "{uncertain_span}" is:"""
QUESTION_GENERATOR_PROMPT = PromptTemplate(
    template=QUESTION_GENERATOR_PROMPT_TEMPLATE,
    input_variables=["user_input", "current_response", "uncertain_span"],
)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/flare/prompts.py`

This file contains 47 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.output_parsers import BaseOutputParser`
- `langchain_core.prompts import PromptTemplate`
- `typing_extensions import override`

#### Classes

This file defines the following classes:

- `FinishedOutputParser`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/flare/prompts.py](../../../../../libs/langchain/langchain_classic/chains/flare/prompts.py)
- **Keyword Index**: [prompts.py_kw.md](./prompts.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

