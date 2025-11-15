# File Documentation: libs/langchain/tests/unit_tests/prompts/test_imports.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/prompts/test_imports.py`
- **Filename**: `test_imports.py`
- **Extension**: `.py`
- **Size**: 726 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/prompts/test_imports.py`.

## Original Source

```py
from langchain_classic import prompts

EXPECTED_ALL = [
    "AIMessagePromptTemplate",
    "BaseChatPromptTemplate",
    "BasePromptTemplate",
    "ChatMessagePromptTemplate",
    "ChatPromptTemplate",
    "FewShotPromptTemplate",
    "FewShotPromptWithTemplates",
    "HumanMessagePromptTemplate",
    "LengthBasedExampleSelector",
    "MaxMarginalRelevanceExampleSelector",
    "MessagesPlaceholder",
    "NGramOverlapExampleSelector",
    "Prompt",
    "PromptTemplate",
    "SemanticSimilarityExampleSelector",
    "StringPromptTemplate",
    "SystemMessagePromptTemplate",
    "load_prompt",
    "FewShotChatMessagePromptTemplate",
]


def test_all_imports() -> None:
    assert set(prompts.__all__) == set(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/prompts/test_imports.py`

This file contains 28 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic import prompts`

#### Functions

This file defines the following functions:

- `test_all_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/prompts/test_imports.py](../../../../../libs/langchain/tests/unit_tests/prompts/test_imports.py)
- **Keyword Index**: [test_imports.py_kw.md](./test_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

