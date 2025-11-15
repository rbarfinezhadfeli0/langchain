# Documentation: fireworks.grit

## File Metadata

- **Path**: `libs/cli/langchain_cli/namespaces/migrate/.grit/patterns/fireworks.grit`
- **Type**: .grit
- **Size**: 619 bytes
- **Lines**: 16

## Original Source

```grit

language python

// This migration is generated automatically - do not manually edit this file
pattern langchain_migrate_fireworks() {
  find_replace_imports(list=[
    [`langchain_community.chat_models.fireworks`, `ChatFireworks`, `langchain_fireworks`, `ChatFireworks`],
    [`langchain_community.llms.fireworks`, `Fireworks`, `langchain_fireworks`, `Fireworks`],
    [`langchain_community.chat_models`, `ChatFireworks`, `langchain_fireworks`, `ChatFireworks`],
    [`langchain_community.llms`, `Fireworks`, `langchain_fireworks`, `Fireworks`]
  ])
}

// Add this for invoking directly
langchain_migrate_fireworks()

```

## Overview

File type: .grit

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_fireworks.grit` or `libs_cli_langchain_cli_namespaces_migrate_.grit_patterns_fireworks.grit_test.py`
