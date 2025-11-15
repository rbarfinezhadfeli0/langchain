# Documentation: ibm.grit

## File Metadata

- **Path**: `libs/cli/langchain_cli/namespaces/migrate/.grit/patterns/ibm.grit`
- **Type**: .grit
- **Size**: 394 bytes
- **Lines**: 14

## Original Source

```grit

language python

// This migration is generated automatically - do not manually edit this file
pattern langchain_migrate_ibm() {
  find_replace_imports(list=[
    [`langchain_community.llms.watsonxllm`, `WatsonxLLM`, `langchain_ibm`, `WatsonxLLM`],
    [`langchain_community.llms`, `WatsonxLLM`, `langchain_ibm`, `WatsonxLLM`]
  ])
}

// Add this for invoking directly
langchain_migrate_ibm()

```

## Overview

File type: .grit

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_ibm.grit` or `libs_cli_langchain_cli_namespaces_migrate_.grit_patterns_ibm.grit_test.py`
