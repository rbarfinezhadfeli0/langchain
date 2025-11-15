# Documentation: libs/core/tests/unit_tests/chat_history/test_chat_history.py

## File Metadata
- **Path**: `libs/core/tests/unit_tests/chat_history/test_chat_history.py`
- **Type**: .py
- **Size**: 3604 bytes (3.52 KB)
- **Lines**: 111
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from collections.abc import Sequence

from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import BaseMessage, HumanMessage


def test_add_message_implementation_only() -> None:
    """Test implementation of add_message only."""

    class SampleChatHistory(BaseChatMessageHistory):
        def __init__(self, *, store: list[BaseMessage]) -> None:
            self.store = store

        def add_message(self, message: BaseMessage) -> None:
            """Add a message to the store."""
            self.store.append(message)

        def clear(self) -> None:
            """Clear the store."""
            raise NotImplementedError

    store: list[BaseMessage] = []
    chat_history = SampleChatHistory(store=store)
    chat_history.add_message(HumanMessage(content="Hello"))
    assert len(store) == 1
    assert store[0] == HumanMessage(content="Hello")
    chat_history.add_message(HumanMessage(content="World"))
    assert len(store) == 2
    assert store[1] == HumanMessage(content="World")

    chat_history.add_messages(
        [
            HumanMessage(content="Hello"),
            HumanMessage(content="World"),
        ]
    )
    assert len(store) == 4
    assert store[2] == HumanMessage(content="Hello")
    assert store[3] == HumanMessage(content="World")


def test_bulk_message_implementation_only() -> None:
    """Test that SampleChatHistory works as expected."""
    store: list[BaseMessage] = []

    class BulkAddHistory(BaseChatMessageHistory):
        def __init__(self, *, store: list[BaseMessage]) -> None:
            self.store = store

        def add_messages(self, message: Sequence[BaseMessage]) -> None:
            """Add a message to the store."""
            self.store.extend(message)

        def clear(self) -> None:
            """Clear the store."""
            raise NotImplementedError

    chat_history = BulkAddHistory(store=store)
    chat_history.add_message(HumanMessage(content="Hello"))
    assert len(store) == 1
    assert store[0] == HumanMessage(content="Hello")
    chat_history.add_message(HumanMessage(content="World"))
    assert len(store) == 2
    assert store[1] == HumanMessage(content="World")

    chat_history.add_messages(
        [
            HumanMessage(content="Hello"),
            HumanMessage(content="World"),
        ]
    )
    assert len(store) == 4
    assert store[2] == HumanMessage(content="Hello")
    assert store[3] == HumanMessage(content="World")


async def test_async_interface() -> None:
    """Test async interface for BaseChatMessageHistory."""

    class BulkAddHistory(BaseChatMessageHistory):
        def __init__(self) -> None:
            self.messages = []

        def add_messages(self, message: Sequence[BaseMessage]) -> None:
            """Add a message to the store."""
            self.messages.extend(message)

        def clear(self) -> None:
            """Clear the store."""
            self.messages.clear()

    chat_history = BulkAddHistory()
    await chat_history.aadd_messages(
        [
            HumanMessage(content="Hello"),
            HumanMessage(content="World"),
        ]
    )
    assert await chat_history.aget_messages() == [
        HumanMessage(content="Hello"),
        HumanMessage(content="World"),
    ]
    await chat_history.aadd_messages([HumanMessage(content="!")])
    assert await chat_history.aget_messages() == [
        HumanMessage(content="Hello"),
        HumanMessage(content="World"),
        HumanMessage(content="!"),
    ]
    await chat_history.aclear()
    assert await chat_history.aget_messages() == []

```

---

## High-Level Overview

**Module Description:**
Test implementation of add_message only.

**Summary:**
- **Imports**: 4 modules/functions imported
- **Classes**: 3 class definitions
- **Functions**: 11 function definitions

---

## Detailed Walkthrough

### Classes

#### `SampleChatHistory` (line 10)

**Methods**: `__init__`, `add_message`, `clear`

#### `BulkAddHistory` (line 46)

**Methods**: `__init__`, `add_messages`, `clear`

#### `BulkAddHistory` (line 80)

**Methods**: `__init__`, `add_messages`, `clear`

### Functions

#### `test_add_message_implementation_only()` (line 7)

Test implementation of add_message only.

#### `test_bulk_message_implementation_only()` (line 42)

Test that SampleChatHistory works as expected.

#### `__init__(self)` (line 11)

#### `add_message(self, message)` (line 14)

Add a message to the store.

#### `clear(self)` (line 18)

Clear the store.

#### `__init__(self)` (line 47)

#### `add_messages(self, message)` (line 50)

Add a message to the store.

#### `clear(self)` (line 54)

Clear the store.

#### `__init__(self)` (line 81)

#### `add_messages(self, message)` (line 84)

Add a message to the store.

#### `clear(self)` (line 88)

Clear the store.

### Dependencies

**Imported modules:**
- `collections.abc.Sequence`
- `langchain_core.chat_history.BaseChatMessageHistory`
- `langchain_core.messages.BaseMessage`
- `langchain_core.messages.HumanMessage`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/core/tests/unit_tests/chat_history/test_chat_history.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
