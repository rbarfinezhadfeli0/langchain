# File Documentation: libs/langchain/tests/unit_tests/chains/test_memory.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_memory.py`
- **Filename**: `test_memory.py`
- **Extension**: `.py`
- **Size**: 1,110 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/chains/test_memory.py`.

## Original Source

```py
import pytest

from langchain_classic.base_memory import BaseMemory
from langchain_classic.chains.conversation.memory import (
    ConversationBufferMemory,
    ConversationBufferWindowMemory,
    ConversationSummaryMemory,
)
from langchain_classic.memory import ReadOnlySharedMemory, SimpleMemory
from tests.unit_tests.llms.fake_llm import FakeLLM


def test_simple_memory() -> None:
    """Test SimpleMemory."""
    memory = SimpleMemory(memories={"baz": "foo"})

    output = memory.load_memory_variables({})

    assert output == {"baz": "foo"}
    assert memory.memory_variables == ["baz"]


@pytest.mark.parametrize(
    "memory",
    [
        ConversationBufferMemory(memory_key="baz"),
        ConversationSummaryMemory(llm=FakeLLM(), memory_key="baz"),
        ConversationBufferWindowMemory(memory_key="baz"),
    ],
)
def test_readonly_memory(memory: BaseMemory) -> None:
    read_only_memory = ReadOnlySharedMemory(memory=memory)
    memory.save_context({"input": "bar"}, {"output": "foo"})

    assert read_only_memory.load_memory_variables({}) == memory.load_memory_variables(
        {},
    )

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/chains/test_memory.py`

This file contains 38 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `pytest`
- `langchain_classic.base_memory import BaseMemory`
- `langchain_classic.chains.conversation.memory import (`
- `langchain_classic.memory import ReadOnlySharedMemory, SimpleMemory`
- `tests.unit_tests.llms.fake_llm import FakeLLM`

#### Functions

This file defines the following functions:

- `test_simple_memory()`
- `test_readonly_memory(memory: BaseMemory)`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/chains/test_memory.py](../../../../../libs/langchain/tests/unit_tests/chains/test_memory.py)
- **Keyword Index**: [test_memory.py_kw.md](./test_memory.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

