# Documentation: libs/langchain/langchain_classic/memory/chat_message_histories/__init__.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/memory/chat_message_histories/__init__.py`
- **Type**: .py
- **Size**: 3514 bytes (3.43 KB)
- **Lines**: 85
- **Last Modified**: 1763196664.0

---

## Original Source

```py
from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer

if TYPE_CHECKING:
    from langchain_community.chat_message_histories import (
        AstraDBChatMessageHistory,
        CassandraChatMessageHistory,
        ChatMessageHistory,
        CosmosDBChatMessageHistory,
        DynamoDBChatMessageHistory,
        ElasticsearchChatMessageHistory,
        FileChatMessageHistory,
        FirestoreChatMessageHistory,
        MomentoChatMessageHistory,
        MongoDBChatMessageHistory,
        Neo4jChatMessageHistory,
        PostgresChatMessageHistory,
        RedisChatMessageHistory,
        RocksetChatMessageHistory,
        SingleStoreDBChatMessageHistory,
        SQLChatMessageHistory,
        StreamlitChatMessageHistory,
        UpstashRedisChatMessageHistory,
        XataChatMessageHistory,
        ZepChatMessageHistory,
    )

# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "AstraDBChatMessageHistory": "langchain_community.chat_message_histories",
    "CassandraChatMessageHistory": "langchain_community.chat_message_histories",
    "ChatMessageHistory": "langchain_community.chat_message_histories",
    "CosmosDBChatMessageHistory": "langchain_community.chat_message_histories",
    "DynamoDBChatMessageHistory": "langchain_community.chat_message_histories",
    "ElasticsearchChatMessageHistory": "langchain_community.chat_message_histories",
    "FileChatMessageHistory": "langchain_community.chat_message_histories",
    "FirestoreChatMessageHistory": "langchain_community.chat_message_histories",
    "MomentoChatMessageHistory": "langchain_community.chat_message_histories",
    "MongoDBChatMessageHistory": "langchain_community.chat_message_histories",
    "Neo4jChatMessageHistory": "langchain_community.chat_message_histories",
    "PostgresChatMessageHistory": "langchain_community.chat_message_histories",
    "RedisChatMessageHistory": "langchain_community.chat_message_histories",
    "RocksetChatMessageHistory": "langchain_community.chat_message_histories",
    "SQLChatMessageHistory": "langchain_community.chat_message_histories",
    "SingleStoreDBChatMessageHistory": "langchain_community.chat_message_histories",
    "StreamlitChatMessageHistory": "langchain_community.chat_message_histories",
    "UpstashRedisChatMessageHistory": "langchain_community.chat_message_histories",
    "XataChatMessageHistory": "langchain_community.chat_message_histories",
    "ZepChatMessageHistory": "langchain_community.chat_message_histories",
}

_import_attribute = create_importer(__package__, deprecated_lookups=DEPRECATED_LOOKUP)


def __getattr__(name: str) -> Any:
    """Look up attributes dynamically."""
    return _import_attribute(name)


__all__ = [
    "AstraDBChatMessageHistory",
    "CassandraChatMessageHistory",
    "ChatMessageHistory",
    "CosmosDBChatMessageHistory",
    "DynamoDBChatMessageHistory",
    "ElasticsearchChatMessageHistory",
    "FileChatMessageHistory",
    "FirestoreChatMessageHistory",
    "MomentoChatMessageHistory",
    "MongoDBChatMessageHistory",
    "Neo4jChatMessageHistory",
    "PostgresChatMessageHistory",
    "RedisChatMessageHistory",
    "RocksetChatMessageHistory",
    "SQLChatMessageHistory",
    "SingleStoreDBChatMessageHistory",
    "StreamlitChatMessageHistory",
    "UpstashRedisChatMessageHistory",
    "XataChatMessageHistory",
    "ZepChatMessageHistory",
]

```

---

## High-Level Overview

**Module Description:**
Look up attributes dynamically.

**Summary:**
- **Imports**: 23 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 1 function definitions

---

## Detailed Walkthrough

### Functions

#### `__getattr__(name)` (line 58)

Look up attributes dynamically.

### Dependencies

**Imported modules:**
- `langchain_classic._api.create_importer`
- `langchain_community.chat_message_histories.AstraDBChatMessageHistory`
- `langchain_community.chat_message_histories.CassandraChatMessageHistory`
- `langchain_community.chat_message_histories.ChatMessageHistory`
- `langchain_community.chat_message_histories.CosmosDBChatMessageHistory`
- `langchain_community.chat_message_histories.DynamoDBChatMessageHistory`
- `langchain_community.chat_message_histories.ElasticsearchChatMessageHistory`
- `langchain_community.chat_message_histories.FileChatMessageHistory`
- `langchain_community.chat_message_histories.FirestoreChatMessageHistory`
- `langchain_community.chat_message_histories.MomentoChatMessageHistory`
- `langchain_community.chat_message_histories.MongoDBChatMessageHistory`
- `langchain_community.chat_message_histories.Neo4jChatMessageHistory`
- `langchain_community.chat_message_histories.PostgresChatMessageHistory`
- `langchain_community.chat_message_histories.RedisChatMessageHistory`
- `langchain_community.chat_message_histories.RocksetChatMessageHistory`
- `langchain_community.chat_message_histories.SQLChatMessageHistory`
- `langchain_community.chat_message_histories.SingleStoreDBChatMessageHistory`
- `langchain_community.chat_message_histories.StreamlitChatMessageHistory`
- `langchain_community.chat_message_histories.UpstashRedisChatMessageHistory`
- `langchain_community.chat_message_histories.XataChatMessageHistory`
- `langchain_community.chat_message_histories.ZepChatMessageHistory`
- `typing.Any`
- `typing.TYPE_CHECKING`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/memory/chat_message_histories/__init___test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
