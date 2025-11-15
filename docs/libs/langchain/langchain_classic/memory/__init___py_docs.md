# Documentation: libs/langchain/langchain_classic/memory/__init__.py

## File Metadata
- **Path**: `libs/langchain/langchain_classic/memory/__init__.py`
- **Type**: .py
- **Size**: 5139 bytes (5.02 KB)
- **Lines**: 127
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""**Memory** maintains Chain state, incorporating context from past runs."""

from typing import TYPE_CHECKING, Any

from langchain_classic._api import create_importer
from langchain_classic.memory.buffer import (
    ConversationBufferMemory,
    ConversationStringBufferMemory,
)
from langchain_classic.memory.buffer_window import ConversationBufferWindowMemory
from langchain_classic.memory.combined import CombinedMemory
from langchain_classic.memory.entity import (
    ConversationEntityMemory,
    InMemoryEntityStore,
    RedisEntityStore,
    SQLiteEntityStore,
    UpstashRedisEntityStore,
)
from langchain_classic.memory.readonly import ReadOnlySharedMemory
from langchain_classic.memory.simple import SimpleMemory
from langchain_classic.memory.summary import ConversationSummaryMemory
from langchain_classic.memory.summary_buffer import ConversationSummaryBufferMemory
from langchain_classic.memory.token_buffer import ConversationTokenBufferMemory
from langchain_classic.memory.vectorstore import VectorStoreRetrieverMemory
from langchain_classic.memory.vectorstore_token_buffer_memory import (
    ConversationVectorStoreTokenBufferMemory,  # avoid circular import
)

if TYPE_CHECKING:
    from langchain_community.chat_message_histories import (
        AstraDBChatMessageHistory,
        CassandraChatMessageHistory,
        ChatMessageHistory,
        CosmosDBChatMessageHistory,
        DynamoDBChatMessageHistory,
        ElasticsearchChatMessageHistory,
        FileChatMessageHistory,
        MomentoChatMessageHistory,
        MongoDBChatMessageHistory,
        PostgresChatMessageHistory,
        RedisChatMessageHistory,
        SingleStoreDBChatMessageHistory,
        SQLChatMessageHistory,
        StreamlitChatMessageHistory,
        UpstashRedisChatMessageHistory,
        XataChatMessageHistory,
        ZepChatMessageHistory,
    )
    from langchain_community.memory.kg import ConversationKGMemory
    from langchain_community.memory.motorhead_memory import MotorheadMemory
    from langchain_community.memory.zep_memory import ZepMemory


# Create a way to dynamically look up deprecated imports.
# Used to consolidate logic for raising deprecation warnings and
# handling optional imports.
DEPRECATED_LOOKUP = {
    "MotorheadMemory": "langchain_community.memory.motorhead_memory",
    "ConversationKGMemory": "langchain_community.memory.kg",
    "ZepMemory": "langchain_community.memory.zep_memory",
    "AstraDBChatMessageHistory": "langchain_community.chat_message_histories",
    "CassandraChatMessageHistory": "langchain_community.chat_message_histories",
    "ChatMessageHistory": "langchain_community.chat_message_histories",
    "CosmosDBChatMessageHistory": "langchain_community.chat_message_histories",
    "DynamoDBChatMessageHistory": "langchain_community.chat_message_histories",
    "ElasticsearchChatMessageHistory": "langchain_community.chat_message_histories",
    "FileChatMessageHistory": "langchain_community.chat_message_histories",
    "MomentoChatMessageHistory": "langchain_community.chat_message_histories",
    "MongoDBChatMessageHistory": "langchain_community.chat_message_histories",
    "PostgresChatMessageHistory": "langchain_community.chat_message_histories",
    "RedisChatMessageHistory": "langchain_community.chat_message_histories",
    "SingleStoreDBChatMessageHistory": "langchain_community.chat_message_histories",
    "SQLChatMessageHistory": "langchain_community.chat_message_histories",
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
    "CombinedMemory",
    "ConversationBufferMemory",
    "ConversationBufferWindowMemory",
    "ConversationEntityMemory",
    "ConversationKGMemory",
    "ConversationStringBufferMemory",
    "ConversationSummaryBufferMemory",
    "ConversationSummaryMemory",
    "ConversationTokenBufferMemory",
    "ConversationVectorStoreTokenBufferMemory",
    "CosmosDBChatMessageHistory",
    "DynamoDBChatMessageHistory",
    "ElasticsearchChatMessageHistory",
    "FileChatMessageHistory",
    "InMemoryEntityStore",
    "MomentoChatMessageHistory",
    "MongoDBChatMessageHistory",
    "MotorheadMemory",
    "PostgresChatMessageHistory",
    "ReadOnlySharedMemory",
    "RedisChatMessageHistory",
    "RedisEntityStore",
    "SQLChatMessageHistory",
    "SQLiteEntityStore",
    "SimpleMemory",
    "SingleStoreDBChatMessageHistory",
    "StreamlitChatMessageHistory",
    "UpstashRedisChatMessageHistory",
    "UpstashRedisEntityStore",
    "VectorStoreRetrieverMemory",
    "XataChatMessageHistory",
    "ZepChatMessageHistory",
    "ZepMemory",
]

```

---

## High-Level Overview

**Module Description:**
**Memory** maintains Chain state, incorporating context from past runs.

**Summary:**
- **Imports**: 39 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 1 function definitions

---

## Detailed Walkthrough

### Functions

#### `__getattr__(name)` (line 84)

Look up attributes dynamically.

### Dependencies

**Imported modules:**
- `langchain_classic._api.create_importer`
- `langchain_classic.memory.buffer.ConversationBufferMemory`
- `langchain_classic.memory.buffer.ConversationStringBufferMemory`
- `langchain_classic.memory.buffer_window.ConversationBufferWindowMemory`
- `langchain_classic.memory.combined.CombinedMemory`
- `langchain_classic.memory.entity.ConversationEntityMemory`
- `langchain_classic.memory.entity.InMemoryEntityStore`
- `langchain_classic.memory.entity.RedisEntityStore`
- `langchain_classic.memory.entity.SQLiteEntityStore`
- `langchain_classic.memory.entity.UpstashRedisEntityStore`
- `langchain_classic.memory.readonly.ReadOnlySharedMemory`
- `langchain_classic.memory.simple.SimpleMemory`
- `langchain_classic.memory.summary.ConversationSummaryMemory`
- `langchain_classic.memory.summary_buffer.ConversationSummaryBufferMemory`
- `langchain_classic.memory.token_buffer.ConversationTokenBufferMemory`
- `langchain_classic.memory.vectorstore.VectorStoreRetrieverMemory`
- `langchain_classic.memory.vectorstore_token_buffer_memory.ConversationVectorStoreTokenBufferMemory`
- `langchain_community.chat_message_histories.AstraDBChatMessageHistory`
- `langchain_community.chat_message_histories.CassandraChatMessageHistory`
- `langchain_community.chat_message_histories.ChatMessageHistory`
- `langchain_community.chat_message_histories.CosmosDBChatMessageHistory`
- `langchain_community.chat_message_histories.DynamoDBChatMessageHistory`
- `langchain_community.chat_message_histories.ElasticsearchChatMessageHistory`
- `langchain_community.chat_message_histories.FileChatMessageHistory`
- `langchain_community.chat_message_histories.MomentoChatMessageHistory`
- `langchain_community.chat_message_histories.MongoDBChatMessageHistory`
- `langchain_community.chat_message_histories.PostgresChatMessageHistory`
- `langchain_community.chat_message_histories.RedisChatMessageHistory`
- `langchain_community.chat_message_histories.SQLChatMessageHistory`
- `langchain_community.chat_message_histories.SingleStoreDBChatMessageHistory`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/langchain/langchain_classic/memory/__init___test.py` or `tests/` directory

---

## Security & Performance Notes

⚠️ **Warning**: May contain deprecated code or APIs

---

*Generated by World's Best Repo Book Generator v1.0.0*
