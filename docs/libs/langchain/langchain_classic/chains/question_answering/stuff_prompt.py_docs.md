# File Documentation: libs/langchain/langchain_classic/chains/question_answering/stuff_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/question_answering/stuff_prompt.py`
- **Filename**: `stuff_prompt.py`
- **Extension**: `.py`
- **Size**: 1,180 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/question_answering/stuff_prompt.py`.

## Original Source

```py
from langchain_core.prompts import PromptTemplate
from langchain_core.prompts.chat import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate,
)

from langchain_classic.chains.prompt_selector import (
    ConditionalPromptSelector,
    is_chat_model,
)

prompt_template = """Use the following pieces of context to answer the question at the end. If you don't know the answer, just say that you don't know, don't try to make up an answer.

{context}

Question: {question}
Helpful Answer:"""  # noqa: E501
PROMPT = PromptTemplate(
    template=prompt_template, input_variables=["context", "question"]
)

system_template = """Use the following pieces of context to answer the user's question.
If you don't know the answer, just say that you don't know, don't try to make up an answer.
----------------
{context}"""  # noqa: E501
messages = [
    SystemMessagePromptTemplate.from_template(system_template),
    HumanMessagePromptTemplate.from_template("{question}"),
]
CHAT_PROMPT = ChatPromptTemplate.from_messages(messages)


PROMPT_SELECTOR = ConditionalPromptSelector(
    default_prompt=PROMPT, conditionals=[(is_chat_model, CHAT_PROMPT)]
)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/question_answering/stuff_prompt.py`

This file contains 37 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompts import PromptTemplate`
- `langchain_core.prompts.chat import (`
- `langchain_classic.chains.prompt_selector import (`

#### Documentation

This file contains 2 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/question_answering/stuff_prompt.py](../../../../../libs/langchain/langchain_classic/chains/question_answering/stuff_prompt.py)
- **Keyword Index**: [stuff_prompt.py_kw.md](./stuff_prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

