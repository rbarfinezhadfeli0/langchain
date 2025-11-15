# File Documentation: libs/langchain/tests/unit_tests/chains/test_retrieval.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_retrieval.py`
- **Filename**: `test_retrieval.py`
- **Extension**: `.py`
- **Size**: 969 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/chains/test_retrieval.py`.

## Original Source

```py
"""Test conversation chain and memory."""

from langchain_core.documents import Document
from langchain_core.language_models import FakeListLLM
from langchain_core.prompts.prompt import PromptTemplate

from langchain_classic.chains import create_retrieval_chain
from tests.unit_tests.retrievers.parrot_retriever import FakeParrotRetriever


def test_create() -> None:
    answer = "I know the answer!"
    llm = FakeListLLM(responses=[answer])
    retriever = FakeParrotRetriever()
    question_gen_prompt = PromptTemplate.from_template("hi! {input} {chat_history}")
    chain = create_retrieval_chain(retriever, question_gen_prompt | llm)

    expected_output = {
        "answer": "I know the answer!",
        "chat_history": "foo",
        "context": [Document(page_content="What is the answer?")],
        "input": "What is the answer?",
    }
    output = chain.invoke({"input": "What is the answer?", "chat_history": "foo"})
    assert output == expected_output

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/chains/test_retrieval.py`

This file contains 26 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.documents import Document`
- `langchain_core.language_models import FakeListLLM`
- `langchain_core.prompts.prompt import PromptTemplate`
- `langchain_classic.chains import create_retrieval_chain`
- `tests.unit_tests.retrievers.parrot_retriever import FakeParrotRetriever`

#### Functions

This file defines the following functions:

- `test_create()`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/chains/test_retrieval.py](../../../../../libs/langchain/tests/unit_tests/chains/test_retrieval.py)
- **Keyword Index**: [test_retrieval.py_kw.md](./test_retrieval.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

