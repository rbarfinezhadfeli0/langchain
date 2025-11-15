# Documentation: double_templating.prompty

## File Metadata

- **Path**: `libs/partners/prompty/tests/unit_tests/prompts/double_templating.prompty`
- **Type**: .prompty
- **Size**: 150 bytes
- **Lines**: 10

## Original Source

```prompty
---
name: IssuePrompt
description: A prompt used to detect if double templating occurs
model:
  api: chat
template: mustache
---

user:
{{user_input}}
```

## Overview

File type: .prompty

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_double_templating.prompty` or `libs_partners_prompty_tests_unit_tests_prompts_double_templating.prompty_test.py`
