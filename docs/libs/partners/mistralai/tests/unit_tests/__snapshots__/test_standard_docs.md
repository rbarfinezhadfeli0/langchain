# Documentation: test_standard.ambr

## File Metadata

- **Path**: `libs/partners/mistralai/tests/unit_tests/__snapshots__/test_standard.ambr`
- **Type**: .ambr
- **Size**: 730 bytes
- **Lines**: 36

## Original Source

```ambr
# serializer version: 1
# name: TestMistralStandard.test_serdes[serialized]
  dict({
    'id': list([
      'langchain',
      'chat_models',
      'mistralai',
      'ChatMistralAI',
    ]),
    'kwargs': dict({
      'endpoint': 'boo',
      'max_concurrent_requests': 64,
      'max_retries': 2,
      'max_tokens': 100,
      'mistral_api_key': dict({
        'id': list([
          'MISTRAL_API_KEY',
        ]),
        'lc': 1,
        'type': 'secret',
      }),
      'model': 'mistral-small',
      'model_kwargs': dict({
        'stop': list([
        ]),
      }),
      'temperature': 0.0,
      'timeout': 60,
      'top_p': 1,
    }),
    'lc': 1,
    'name': 'ChatMistralAI',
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
