# Documentation: everything.grit

## File Metadata

- **Path**: `libs/cli/langchain_cli/namespaces/migrate/.grit/patterns/everything.grit`
- **Type**: .grit
- **Size**: 487 bytes
- **Lines**: 18

## Original Source

```grit
language python

pattern langchain_all_migrations() {
  any {
    langchain_migrate_community_to_core(),
    langchain_migrate_fireworks(),
    langchain_migrate_ibm(),
    langchain_migrate_langchain_to_core(),
    langchain_migrate_langchain_to_langchain_community(),
    langchain_migrate_langchain_to_textsplitters(),
    langchain_migrate_openai(),
    langchain_migrate_pinecone(),
    langchain_migrate_anthropic(),
    replace_pydantic_v1_shim()
  }
}

langchain_all_migrations()
```

## Overview

File type: .grit

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_everything.grit` or `libs_cli_langchain_cli_namespaces_migrate_.grit_patterns_everything.grit_test.py`
