# Documentation: test_standard.ambr

## File Metadata

- **Path**: `libs/partners/anthropic/tests/unit_tests/__snapshots__/test_standard.ambr`
- **Type**: .ambr
- **Size**: 735 bytes
- **Lines**: 33

## Original Source

```ambr
# serializer version: 1
# name: TestAnthropicStandard.test_serdes[serialized]
  dict({
    'id': list([
      'langchain',
      'chat_models',
      'anthropic',
      'ChatAnthropic',
    ]),
    'kwargs': dict({
      'anthropic_api_key': dict({
        'id': list([
          'ANTHROPIC_API_KEY',
        ]),
        'lc': 1,
        'type': 'secret',
      }),
      'anthropic_api_url': 'https://api.anthropic.com',
      'default_request_timeout': 60.0,
      'max_retries': 2,
      'max_tokens': 100,
      'model': 'claude-3-haiku-20240307',
      'stop_sequences': list([
      ]),
      'stream_usage': True,
      'temperature': 0.0,
    }),
    'lc': 1,
    'name': 'ChatAnthropic',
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
