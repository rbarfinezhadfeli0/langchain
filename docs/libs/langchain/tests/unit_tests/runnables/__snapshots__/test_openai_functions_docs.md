# Documentation: test_openai_functions.ambr

## File Metadata

- **Path**: `libs/langchain/tests/unit_tests/runnables/__snapshots__/test_openai_functions.ambr`
- **Type**: .ambr
- **Size**: 735 bytes
- **Lines**: 32

## Original Source

```ambr
# serializer version: 1
# name: test_openai_functions_router
  list([
    dict({
      'description': 'Sends the draft for revision.',
      'name': 'revise',
      'parameters': dict({
        'properties': dict({
          'notes': dict({
            'description': "The editor's notes to guide the revision.",
            'type': 'string',
          }),
        }),
        'type': 'object',
      }),
    }),
    dict({
      'description': 'Accepts the draft.',
      'name': 'accept',
      'parameters': dict({
        'properties': dict({
          'draft': dict({
            'description': 'The draft to accept.',
            'type': 'string',
          }),
        }),
        'type': 'object',
      }),
    }),
  ])
# ---

```

## Overview

File type: .ambr

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
