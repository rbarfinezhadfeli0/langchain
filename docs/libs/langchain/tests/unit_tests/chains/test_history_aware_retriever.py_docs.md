# File Documentation: libs/langchain/tests/unit_tests/chains/test_history_aware_retriever.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_history_aware_retriever.py`
- **Filename**: `test_history_aware_retriever.py`
- **Extension**: `.py`
- **Size**: 1,135 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/chains/test_history_aware_retriever.py`.

## Original Source

```py
from langchain_core.documents import Document
from langchain_core.language_models import FakeListLLM
from langchain_core.prompts import PromptTemplate

from langchain_classic.chains import create_history_aware_retriever
from tests.unit_tests.retrievers.parrot_retriever import FakeParrotRetriever


def test_create() -> None:
    answer = "I know the answer!"
    llm = FakeListLLM(responses=[answer])
    retriever = FakeParrotRetriever()
    question_gen_prompt = PromptTemplate.from_template("hi! {input} {chat_history}")
    chain = create_history_aware_retriever(llm, retriever, question_gen_prompt)
    expected_output = [Document(page_content="What is the answer?")]
    output = chain.invoke({"input": "What is the answer?", "chat_history": []})
    assert output == expected_output

    output = chain.invoke({"input": "What is the answer?"})
    assert output == expected_output

    expected_output = [Document(page_content="I know the answer!")]
    output = chain.invoke(
        {
            "input": "What is the answer?",
            "chat_history": ["hi", "hi"],
        },
    )
    assert output == expected_output

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/chains/test_history_aware_retriever.py`

This file contains 30 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_core.documents import Document`
- `langchain_core.language_models import FakeListLLM`
- `langchain_core.prompts import PromptTemplate`
- `langchain_classic.chains import create_history_aware_retriever`
- `tests.unit_tests.retrievers.parrot_retriever import FakeParrotRetriever`

#### Functions

This file defines the following functions:

- `test_create()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/chains/test_history_aware_retriever.py](../../../../../libs/langchain/tests/unit_tests/chains/test_history_aware_retriever.py)
- **Keyword Index**: [test_history_aware_retriever.py_kw.md](./test_history_aware_retriever.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

