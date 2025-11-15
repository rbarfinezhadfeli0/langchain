# File Documentation: libs/langchain_v1/tests/unit_tests/agents/specifications/return_direct.json

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/specifications/return_direct.json`
- **Filename**: `return_direct.json`
- **Extension**: `.json`
- **Size**: 1,471 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/langchain_v1/tests/unit_tests/agents/specifications/return_direct.json`.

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

## High-Level Overview

**File**: `libs/langchain_v1/tests/unit_tests/agents/specifications/return_direct.json`

This file contains 48 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.json` format.

The file contains 48 lines of configuration data.

## Related Files

- **Source**: [libs/langchain_v1/tests/unit_tests/agents/specifications/return_direct.json](../../../../../../libs/langchain_v1/tests/unit_tests/agents/specifications/return_direct.json)
- **Keyword Index**: [return_direct.json_kw.md](./return_direct.json_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

