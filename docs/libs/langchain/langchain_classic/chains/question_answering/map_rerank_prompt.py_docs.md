# File Documentation: libs/langchain/langchain_classic/chains/question_answering/map_rerank_prompt.py

## File Metadata

- **Path**: `libs/langchain/langchain_classic/chains/question_answering/map_rerank_prompt.py`
- **Filename**: `map_rerank_prompt.py`
- **Extension**: `.py`
- **Size**: 1,630 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/langchain_classic/chains/question_answering/map_rerank_prompt.py`.

## Original Source

```py
from langchain_core.prompts import PromptTemplate

from langchain_classic.output_parsers.regex import RegexParser

output_parser = RegexParser(
    regex=r"(.*?)\nScore: (\d*)",
    output_keys=["answer", "score"],
)

prompt_template = """Use the following pieces of context to answer the question at the end. If you don't know the answer, just say that you don't know, don't try to make up an answer.

In addition to giving an answer, also return a score of how fully it answered the user's question. This should be in the following format:

Question: [question here]
Helpful Answer: [answer here]
Score: [score between 0 and 100]

How to determine the score:
- Higher is a better answer
- Better responds fully to the asked question, with sufficient level of detail
- If you do not know the answer based on the context, that should be a score of 0
- Don't be overconfident!

Example #1

Context:
---------
Apples are red
---------
Question: what color are apples?
Helpful Answer: red
Score: 100

Example #2

Context:
---------
it was night and the witness forgot his glasses. he was not sure if it was a sports car or an suv
---------
Question: what type was the car?
Helpful Answer: a sports car or an suv
Score: 60

Example #3

Context:
---------
Pears are either red or orange
---------
Question: what color are apples?
Helpful Answer: This document does not answer the question
Score: 0

Begin!

Context:
---------
{context}
---------
Question: {question}
Helpful Answer:"""  # noqa: E501
PROMPT = PromptTemplate(
    template=prompt_template,
    input_variables=["context", "question"],
    output_parser=output_parser,
)

```

## High-Level Overview

**File**: `libs/langchain/langchain_classic/chains/question_answering/map_rerank_prompt.py`

This file contains 67 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.prompts import PromptTemplate`
- `langchain_classic.output_parsers.regex import RegexParser`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/langchain_classic/chains/question_answering/map_rerank_prompt.py](../../../../../libs/langchain/langchain_classic/chains/question_answering/map_rerank_prompt.py)
- **Keyword Index**: [map_rerank_prompt.py_kw.md](./map_rerank_prompt.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

