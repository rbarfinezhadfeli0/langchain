# File Documentation: libs/langchain/tests/unit_tests/memory/chat_message_histories/test_imports.py

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/memory/chat_message_histories/test_imports.py`
- **Filename**: `test_imports.py`
- **Extension**: `.py`
- **Size**: 845 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain/tests/unit_tests/memory/chat_message_histories/test_imports.py`.

## Original Source

```py
from langchain_classic.memory import chat_message_histories

EXPECTED_ALL = [
    "AstraDBChatMessageHistory",
    "ChatMessageHistory",
    "CassandraChatMessageHistory",
    "CosmosDBChatMessageHistory",
    "DynamoDBChatMessageHistory",
    "ElasticsearchChatMessageHistory",
    "FileChatMessageHistory",
    "FirestoreChatMessageHistory",
    "MomentoChatMessageHistory",
    "MongoDBChatMessageHistory",
    "PostgresChatMessageHistory",
    "RedisChatMessageHistory",
    "RocksetChatMessageHistory",
    "SQLChatMessageHistory",
    "StreamlitChatMessageHistory",
    "SingleStoreDBChatMessageHistory",
    "XataChatMessageHistory",
    "ZepChatMessageHistory",
    "UpstashRedisChatMessageHistory",
    "Neo4jChatMessageHistory",
]


def test_imports() -> None:
    assert sorted(chat_message_histories.__all__) == sorted(EXPECTED_ALL)

```

## High-Level Overview

**File**: `libs/langchain/tests/unit_tests/memory/chat_message_histories/test_imports.py`

This file contains 29 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `langchain_classic.memory import chat_message_histories`

#### Functions

This file defines the following functions:

- `test_imports()`

## Related Files

- **Source**: [libs/langchain/tests/unit_tests/memory/chat_message_histories/test_imports.py](../../../../../../libs/langchain/tests/unit_tests/memory/chat_message_histories/test_imports.py)
- **Keyword Index**: [test_imports.py_kw.md](./test_imports.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

