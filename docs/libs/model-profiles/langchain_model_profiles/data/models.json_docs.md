# File Documentation: libs/model-profiles/langchain_model_profiles/data/models.json

## File Metadata

- **Path**: `libs/model-profiles/langchain_model_profiles/data/models.json`
- **Filename**: `models.json`
- **Extension**: `.json`
- **Size**: 355,599 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/model-profiles/langchain_model_profiles/data/models.json`.

## Original Source

```json
{
  "amazon-bedrock": {
    "doc": "https://docs.aws.amazon.com/bedrock/latest/userguide/models-supported.html",
    "env": [
      "AWS_ACCESS_KEY_ID",
      "AWS_SECRET_ACCESS_KEY",
      "AWS_REGION"
    ],
    "id": "amazon-bedrock",
    "models": {
      "ai21.jamba-1-5-large-v1:0": {
        "attachment": false,
        "cost": {
          "input": 2,
          "output": 8
        },
        "id": "ai21.jamba-1-5-large-v1:0",
        "knowledge": "2024-08",
        "last_updated": "2024-08-15",
        "limit": {
          "context": 256000,
          "output": 4096
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Jamba 1.5 Large",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-08-15",
        "temperature": true,
        "tool_call": true
      },
      "ai21.jamba-1-5-mini-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.2,
          "output": 0.4
        },
        "id": "ai21.jamba-1-5-mini-v1:0",
        "knowledge": "2024-08",
        "last_updated": "2024-08-15",
        "limit": {
          "context": 256000,
          "output": 4096
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Jamba 1.5 Mini",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-08-15",
        "temperature": true,
        "tool_call": true
      },
      "amazon.nova-lite-v1:0": {
        "attachment": true,
        "cost": {
          "cache_read": 0.015,
          "input": 0.06,
          "output": 0.24
        },
        "id": "amazon.nova-lite-v1:0",
        "knowledge": "2024-10",
        "last_updated": "2024-12-03",
        "limit": {
          "context": 300000,
          "output": 8192
        },
        "modalities": {
          "input": [
            "text",
            "image",
            "video"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Nova Lite",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-12-03",
        "temperature": true,
        "tool_call": true
      },
      "amazon.nova-micro-v1:0": {
        "attachment": false,
        "cost": {
          "cache_read": 0.00875,
          "input": 0.035,
          "output": 0.14
        },
        "id": "amazon.nova-micro-v1:0",
        "knowledge": "2024-10",
        "last_updated": "2024-12-03",
        "limit": {
          "context": 128000,
          "output": 8192
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Nova Micro",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-12-03",
        "temperature": true,
        "tool_call": true
      },
      "amazon.nova-premier-v1:0": {
        "attachment": true,
        "cost": {
          "input": 2.5,
          "output": 12.5
        },
        "id": "amazon.nova-premier-v1:0",
        "knowledge": "2024-10",
        "last_updated": "2024-12-03",
        "limit": {
          "context": 1000000,
          "output": 16384
        },
        "modalities": {
          "input": [
            "text",
            "image",
            "video"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Nova Premier",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2024-12-03",
        "temperature": true,
        "tool_call": true
      },
      "amazon.nova-pro-v1:0": {
        "attachment": true,
        "cost": {
          "cache_read": 0.2,
          "input": 0.8,
          "output": 3.2
        },
        "id": "amazon.nova-pro-v1:0",
        "knowledge": "2024-10",
        "last_updated": "2024-12-03",
        "limit": {
          "context": 300000,
          "output": 8192
        },
        "modalities": {
          "input": [
            "text",
            "image",
            "video"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Nova Pro",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-12-03",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-3-5-haiku-20241022-v1:0": {
        "attachment": true,
        "cost": {
          "cache_read": 0.08,
          "cache_write": 1,
          "input": 0.8,
          "output": 4
        },
        "id": "anthropic.claude-3-5-haiku-20241022-v1:0",
        "knowledge": "2024-07",
        "last_updated": "2024-10-22",
        "limit": {
          "context": 200000,
          "output": 8192
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Claude Haiku 3.5",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-10-22",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-3-5-sonnet-20240620-v1:0": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "anthropic.claude-3-5-sonnet-20240620-v1:0",
        "knowledge": "2024-04",
        "last_updated": "2024-06-20",
        "limit": {
          "context": 200000,
          "output": 8192
        },
        "modalities": {
          "input": [
            "text",
            "image"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Claude Sonnet 3.5",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-06-20",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-3-5-sonnet-20241022-v2:0": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "anthropic.claude-3-5-sonnet-20241022-v2:0",
        "knowledge": "2024-04",
        "last_updated": "2024-10-22",
        "limit": {
          "context": 200000,
          "output": 8192
        },
        "modalities": {
          "input": [
            "text",
            "image"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Claude Sonnet 3.5 v2",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-10-22",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-3-7-sonnet-20250219-v1:0": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "anthropic.claude-3-7-sonnet-20250219-v1:0",
        "knowledge": "2024-04",
        "last_updated": "2025-02-19",
        "limit": {
          "context": 200000,
          "output": 8192
        },
        "modalities": {
          "input": [
            "text",
            "image"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Claude Sonnet 3.7",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2025-02-19",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-3-haiku-20240307-v1:0": {
        "attachment": true,
        "cost": {
          "input": 0.25,
          "output": 1.25
        },
        "id": "anthropic.claude-3-haiku-20240307-v1:0",
        "knowledge": "2024-02",
        "last_updated": "2024-03-13",
        "limit": {
          "context": 200000,
          "output": 4096
        },
        "modalities": {
          "input": [
            "text",
            "image"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Claude Haiku 3",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-03-13",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-3-opus-20240229-v1:0": {
        "attachment": true,
        "cost": {
          "input": 15,
          "output": 75
        },
        "id": "anthropic.claude-3-opus-20240229-v1:0",
        "knowledge": "2023-08",
        "last_updated": "2024-02-29",
        "limit": {
          "context": 200000,
          "output": 4096
        },
        "modalities": {
          "input": [
            "text",
            "image"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Claude Opus 3",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-02-29",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-3-sonnet-20240229-v1:0": {
        "attachment": true,
        "cost": {
          "input": 3,
          "output": 15
        },
        "id": "anthropic.claude-3-sonnet-20240229-v1:0",
        "knowledge": "2023-08",
        "last_updated": "2024-03-04",
        "limit": {
          "context": 200000,
          "output": 4096
        },
        "modalities": {
          "input": [
            "text",
            "image"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Claude Sonnet 3",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-03-04",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-haiku-4-5-20251001-v1:0": {
        "attachment": true,
        "cost": {
          "cache_read": 0.1,
          "cache_write": 1.25,
          "input": 1,
          "output": 5
        },
        "id": "anthropic.claude-haiku-4-5-20251001-v1:0",
        "knowledge": "2025-02-28",
        "last_updated": "2025-10-15",
        "limit": {
          "context": 200000,
          "output": 64000
        },
        "modalities": {
          "input": [
            "text",
            "image"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Claude Haiku 4.5",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-10-15",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-instant-v1": {
        "attachment": false,
        "cost": {
          "input": 0.8,
          "output": 2.4
        },
        "id": "anthropic.claude-instant-v1",
        "knowledge": "2023-08",
        "last_updated": "2023-03-01",
        "limit": {
          "context": 100000,
          "output": 4096
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Claude Instant",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2023-03-01",
        "temperature": true,
        "tool_call": false
      },
      "anthropic.claude-opus-4-1-20250805-v1:0": {
        "attachment": true,
        "cost": {
          "cache_read": 1.5,
          "cache_write": 18.75,
          "input": 15,
          "output": 75
        },
        "id": "anthropic.claude-opus-4-1-20250805-v1:0",
        "knowledge": "2025-03-31",
        "last_updated": "2025-08-05",
        "limit": {
          "context": 200000,
          "output": 32000
        },
        "modalities": {
          "input": [
            "text",
            "image"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Claude Opus 4.1",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-08-05",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-opus-4-20250514-v1:0": {
        "attachment": true,
        "cost": {
          "cache_read": 1.5,
          "cache_write": 18.75,
          "input": 15,
          "output": 75
        },
        "id": "anthropic.claude-opus-4-20250514-v1:0",
        "knowledge": "2024-04",
        "last_updated": "2025-05-22",
        "limit": {
          "context": 200000,
```

*(Showing first 500 of 14799 lines)*

## High-Level Overview

**File**: `libs/model-profiles/langchain_model_profiles/data/models.json`

This file contains 14,799 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.json` format.

The file contains 14,799 lines of configuration data.

## Related Files

- **Source**: [libs/model-profiles/langchain_model_profiles/data/models.json](../../../../libs/model-profiles/langchain_model_profiles/data/models.json)
- **Keyword Index**: [models.json_kw.md](./models.json_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

