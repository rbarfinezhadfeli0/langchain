# Documentation: test_memory.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/chains/test_memory.py`
- **Type**: .py
- **Size**: 1110 bytes
- **Lines**: 38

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

## Overview

This is a Python source file: `test_memory.py`

- Contains function definitions
- Imports external modules

### Module Documentation

Test SimpleMemory.

## Detailed Analysis

### Functions

#### `test_simple_memory()`
- Returns: `None`

#### `test_readonly_memory(memory: BaseMemory)`
- Returns: `None`

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
