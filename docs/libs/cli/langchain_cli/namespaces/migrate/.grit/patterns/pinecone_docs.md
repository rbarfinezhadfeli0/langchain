# Documentation: pinecone.grit

## File Metadata

- **Path**: `libs/cli/langchain_cli/namespaces/migrate/.grit/patterns/pinecone.grit`
- **Type**: .grit
- **Size**: 420 bytes
- **Lines**: 14

## Original Source

```grit

language python

// This migration is generated automatically - do not manually edit this file
pattern langchain_migrate_pinecone() {
  find_replace_imports(list=[
    [`langchain_community.vectorstores.pinecone`, `Pinecone`, `langchain_pinecone`, `Pinecone`],
    [`langchain_community.vectorstores`, `Pinecone`, `langchain_pinecone`, `Pinecone`]
  ])
}

// Add this for invoking directly
langchain_migrate_pinecone()

```

## Overview

File type: .grit

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_pinecone.grit` or `libs_cli_langchain_cli_namespaces_migrate_.grit_patterns_pinecone.grit_test.py`
