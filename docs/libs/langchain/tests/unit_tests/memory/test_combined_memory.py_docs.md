# File Documentation: libs/langchain/tests/unit_tests/memory/test_combined_memory.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/memory/test_combined_memory.py`
- **Filename**: `test_combined_memory.py`
- **Extension**: `.py`
- **Size**: 1,709 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/memory/test_combined_memory.py`.

## Original Source

```py
"""Test for CombinedMemory class."""

import re

import pytest

from langchain_classic.memory import CombinedMemory, ConversationBufferMemory


@pytest.fixture
def example_memory() -> list[ConversationBufferMemory]:
    example_1 = ConversationBufferMemory(memory_key="foo")
    example_2 = ConversationBufferMemory(memory_key="bar")
    example_3 = ConversationBufferMemory(memory_key="bar")
    return [example_1, example_2, example_3]


def test_basic_functionality(example_memory: list[ConversationBufferMemory]) -> None:
    """Test basic functionality of methods exposed by class."""
    combined_memory = CombinedMemory(memories=[example_memory[0], example_memory[1]])
    assert combined_memory.memory_variables == ["foo", "bar"]
    assert combined_memory.load_memory_variables({}) == {"foo": "", "bar": ""}
    combined_memory.save_context(
        {"input": "Hello there"},
        {"output": "Hello, how can I help you?"},
    )
    assert combined_memory.load_memory_variables({}) == {
        "foo": "Human: Hello there\nAI: Hello, how can I help you?",
        "bar": "Human: Hello there\nAI: Hello, how can I help you?",
    }
    combined_memory.clear()
    assert combined_memory.load_memory_variables({}) == {"foo": "", "bar": ""}


def test_repeated_memory_var(example_memory: list[ConversationBufferMemory]) -> None:
    """Test raising error when repeated memory variables found."""
    with pytest.raises(
        ValueError,
        match=re.escape(
            "Value error, The same variables {'bar'} are found in "
            "multiplememory object, which is not allowed by CombinedMemory."
        ),
    ):
        CombinedMemory(memories=[example_memory[1], example_memory[2]])

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/memory/test_combined_memory.py`

This file contains 45 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `re`
- `pytest`
- `langchain_classic.memory import CombinedMemory, ConversationBufferMemory`

#### Functions

This file defines the following functions:

- `example_memory()`
- `test_basic_functionality(example_memory: list[ConversationBufferMemory])`
- `test_repeated_memory_var(example_memory: list[ConversationBufferMemory])`

#### Documentation

This file contains 3 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/memory/test_combined_memory.py](../../../../../libs/langchain/tests/unit_tests/memory/test_combined_memory.py)
- **Keyword Index**: [test_combined_memory.py_kw.md](./test_combined_memory.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

