# Documentation: astradb.grit

## File Metadata

- **Path**: `libs/cli/langchain_cli/namespaces/migrate/.grit/patterns/astradb.grit`
- **Type**: .grit
- **Size**: 1681 bytes
- **Lines**: 68

## Original Source

```grit

language python

// This migration is generated automatically - do not manually edit this file
pattern langchain_migrate_astradb() {
  find_replace_imports(list=[

            [
                `langchain_community.vectorstores.astradb`,
                `AstraDB`,
                `langchain_astradb`,
                `AstraDBVectorStore`
            ]
            ,

            [
                `langchain_community.storage.astradb`,
                `AstraDBByteStore`,
                `langchain_astradb`,
                `AstraDBByteStore`
            ]
            ,

            [
                `langchain_community.storage.astradb`,
                `AstraDBStore`,
                `langchain_astradb`,
                `AstraDBStore`
            ]
            ,

            [
                `langchain_community.cache`,
                `AstraDBCache`,
                `langchain_astradb`,
                `AstraDBCache`
            ]
            ,

            [
                `langchain_community.cache`,
                `AstraDBSemanticCache`,
                `langchain_astradb`,
                `AstraDBSemanticCache`
            ]
            ,

            [
                `langchain_community.chat_message_histories.astradb`,
                `AstraDBChatMessageHistory`,
                `langchain_astradb`,
                `AstraDBChatMessageHistory`
            ]
            ,

            [
                `langchain_community.document_loaders.astradb`,
                `AstraDBLoader`,
                `langchain_astradb`,
                `AstraDBLoader`
            ]
            
  ])
}

// Add this for invoking directly
langchain_migrate_astradb()

```

## Overview

File type: .grit

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_astradb.grit` or `libs_cli_langchain_cli_namespaces_migrate_.grit_patterns_astradb.grit_test.py`
