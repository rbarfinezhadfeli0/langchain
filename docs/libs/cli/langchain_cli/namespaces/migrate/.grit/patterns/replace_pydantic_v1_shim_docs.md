# Documentation: replace_pydantic_v1_shim.grit

## File Metadata

- **Path**: `libs/cli/langchain_cli/namespaces/migrate/.grit/patterns/replace_pydantic_v1_shim.grit`
- **Type**: .grit
- **Size**: 1123 bytes
- **Lines**: 37

## Original Source

```grit
language python

// This migration is generated automatically - do not manually edit this file
pattern replace_pydantic_v1_shim() {
    `from $IMPORT import $...` where {
        or {
            and {
                $IMPORT <: or {
                    "langchain_core.pydantic_v1",
                    "langchain.pydantic_v1",
                    "langserve.pydantic_v1",
                },
                $IMPORT => `pydantic`
            },
            and {
                $IMPORT <: or {
                    "langchain_core.pydantic_v1.data_classes",
                    "langchain.pydantic_v1.data_classes",
                    "langserve.pydantic_v1.data_classes",
                },
                $IMPORT => `pydantic.data_classes`
            },
            and {
                $IMPORT <: or {
                    "langchain_core.pydantic_v1.main",
                    "langchain.pydantic_v1.main",
                    "langserve.pydantic_v1.main",
                },
                $IMPORT => `pydantic.main`
            },
        }
    }
}

// Add this for invoking directly
 replace_pydantic_v1_shim()

```

## Overview

File type: .grit

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_replace_pydantic_v1_shim.grit` or `libs_cli_langchain_cli_namespaces_migrate_.grit_patterns_replace_pydantic_v1_shim.grit_test.py`
