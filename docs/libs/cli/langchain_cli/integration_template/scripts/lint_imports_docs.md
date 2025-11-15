# Documentation: lint_imports.sh

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/scripts/lint_imports.sh`
- **Type**: .sh
- **Size**: 497 bytes
- **Lines**: 19

## Original Source

```sh
#!/bin/bash

set -eu

# Initialize a variable to keep track of errors
errors=0

# make sure not importing from langchain, langchain_experimental, or langchain_community
git --no-pager grep '^from langchain\.' . && errors=$((errors+1))
git --no-pager grep '^from langchain_experimental\.' . && errors=$((errors+1))
git --no-pager grep '^from langchain_community\.' . && errors=$((errors+1))

# Decide on an exit status based on the errors
if [ "$errors" -gt 0 ]; then
    exit 1
else
    exit 0
fi

```

## Overview

File type: .sh

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_lint_imports.sh` or `libs_cli_langchain_cli_integration_template_scripts_lint_imports.sh_test.py`
