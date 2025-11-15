# Documentation: return_direct.json

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/specifications/return_direct.json`
- **Type**: .json
- **Size**: 1471 bytes
- **Lines**: 48

## Original Source

```json
[
  {
    "name": "Scenario: NO return_direct, NO response_format",
    "returnDirect": false,
    "responseFormat": null,
    "expectedToolCalls": 10,
    "expectedLastMessage": "Attempts: 10",
    "expectedStructuredResponse": null
  },
  {
    "name": "Scenario: NO return_direct, YES response_format",
    "returnDirect": false,
    "responseFormat": {
      "type": "object",
      "properties": {
        "attempts": { "type": "number" },
        "succeeded": { "type": "boolean" }
      },
      "required": ["attempts", "succeeded"]
    },
    "expectedToolCalls": 10,
    "expectedLastMessage": "Returning structured response: {'attempts': 10, 'succeeded': True}",
    "expectedStructuredResponse": { "attempts": 10, "succeeded": true }
  },
  {
    "name": "Scenario: YES return_direct, NO response_format",
    "returnDirect": true,
    "responseFormat": null,
    "expectedToolCalls": 1,
    "expectedLastMessage": "{\"status\": \"pending\", \"attempts\": 1}",
    "expectedStructuredResponse": null
  },
  {
    "name": "Scenario: YES return_direct, YES response_format",
    "returnDirect": true,
    "responseFormat": {
      "type": "object",
      "properties": {
        "attempts": { "type": "number" },
        "succeeded": { "type": "boolean" }
      },
      "required": ["attempts", "succeeded"]
    },
    "expectedToolCalls": 1,
    "expectedLastMessage": "{\"status\": \"pending\", \"attempts\": 1}",
    "expectedStructuredResponse": null
  }
]
```

## Overview

This is a configuration file in JSON format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_return_direct.json` or `libs_langchain_v1_tests_unit_tests_agents_specifications_return_direct.json_test.py`
