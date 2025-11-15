# Documentation: test_standard.ambr

## File Metadata

- **Path**: `libs/partners/groq/tests/unit_tests/__snapshots__/test_standard.ambr`
- **Type**: .ambr
- **Size**: 647 bytes
- **Lines**: 32

## Original Source

```ambr
# serializer version: 1
# name: TestGroqStandard.test_serdes[serialized]
  dict({
    'id': list([
      'langchain_groq',
      'chat_models',
      'ChatGroq',
    ]),
    'kwargs': dict({
      'groq_api_key': dict({
        'id': list([
          'GROQ_API_KEY',
        ]),
        'lc': 1,
        'type': 'secret',
      }),
      'max_retries': 2,
      'max_tokens': 100,
      'model_name': 'llama-3.1-8b-instant',
      'n': 1,
      'request_timeout': 60.0,
      'service_tier': 'on_demand',
      'stop': list([
      ]),
      'temperature': 1e-08,
    }),
    'lc': 1,
    'name': 'ChatGroq',
    'type': 'constructor',
  })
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
