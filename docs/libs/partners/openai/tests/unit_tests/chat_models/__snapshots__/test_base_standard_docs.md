# Documentation: test_base_standard.ambr

## File Metadata

- **Path**: `libs/partners/openai/tests/unit_tests/chat_models/__snapshots__/test_base_standard.ambr`
- **Type**: .ambr
- **Size**: 638 bytes
- **Lines**: 32

## Original Source

```ambr
# serializer version: 1
# name: TestOpenAIStandard.test_serdes[serialized]
  dict({
    'id': list([
      'langchain',
      'chat_models',
      'openai',
      'ChatOpenAI',
    ]),
    'kwargs': dict({
      'max_retries': 2,
      'max_tokens': 100,
      'model_name': 'gpt-3.5-turbo',
      'openai_api_key': dict({
        'id': list([
          'OPENAI_API_KEY',
        ]),
        'lc': 1,
        'type': 'secret',
      }),
      'request_timeout': 60.0,
      'stop': list([
      ]),
      'stream_usage': True,
      'temperature': 0.0,
    }),
    'lc': 1,
    'name': 'ChatOpenAI',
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
