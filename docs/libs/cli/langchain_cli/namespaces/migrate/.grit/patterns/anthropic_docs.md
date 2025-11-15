# Documentation: anthropic.grit

## File Metadata

- **Path**: `libs/cli/langchain_cli/namespaces/migrate/.grit/patterns/anthropic.grit`
- **Type**: .grit
- **Size**: 619 bytes
- **Lines**: 16

## Original Source

```grit

language python

// This migration is generated automatically - do not manually edit this file
pattern langchain_migrate_anthropic() {
  find_replace_imports(list=[
    [`langchain_community.chat_models.anthropic`, `ChatAnthropic`, `langchain_anthropic`, `ChatAnthropic`],
    [`langchain_community.llms.anthropic`, `Anthropic`, `langchain_anthropic`, `Anthropic`],
    [`langchain_community.chat_models`, `ChatAnthropic`, `langchain_anthropic`, `ChatAnthropic`],
    [`langchain_community.llms`, `Anthropic`, `langchain_anthropic`, `Anthropic`]
  ])
}

// Add this for invoking directly
langchain_migrate_anthropic()

```

## Overview

File type: .grit

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_anthropic.grit` or `libs_cli_langchain_cli_namespaces_migrate_.grit_patterns_anthropic.grit_test.py`
