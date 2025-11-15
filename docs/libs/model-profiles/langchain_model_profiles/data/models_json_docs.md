# Documentation: libs/model-profiles/langchain_model_profiles/data/models.json

## File Metadata
- **Path**: `libs/model-profiles/langchain_model_profiles/data/models.json`
- **Type**: .json
- **Size**: 355599 bytes (347.26 KB)
- **Lines**: 14799
- **Last Modified**: 1763196665.0

---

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
        "name": "Claude Opus 4",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-05-22",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-sonnet-4-20250514-v1:0": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "anthropic.claude-sonnet-4-20250514-v1:0",
        "knowledge": "2024-04",
        "last_updated": "2025-05-22",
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
        "name": "Claude Sonnet 4",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-05-22",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-sonnet-4-5-20250929-v1:0": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "anthropic.claude-sonnet-4-5-20250929-v1:0",
        "knowledge": "2025-07-31",
        "last_updated": "2025-09-29",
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
        "name": "Claude Sonnet 4.5",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-09-29",
        "temperature": true,
        "tool_call": true
      },
      "anthropic.claude-v2": {
        "attachment": false,
        "cost": {
          "input": 8,
          "output": 24
        },
        "id": "anthropic.claude-v2",
        "knowledge": "2023-08",
        "last_updated": "2023-07-11",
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
        "name": "Claude 2",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2023-07-11",
        "temperature": true,
        "tool_call": false
      },
      "anthropic.claude-v2:1": {
        "attachment": false,
        "cost": {
          "input": 8,
          "output": 24
        },
        "id": "anthropic.claude-v2:1",
        "knowledge": "2023-08",
        "last_updated": "2023-11-21",
        "limit": {
          "context": 200000,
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
        "name": "Claude 2.1",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2023-11-21",
        "temperature": true,
        "tool_call": false
      },
      "cohere.command-light-text-v14": {
        "attachment": false,
        "cost": {
          "input": 0.3,
          "output": 0.6
        },
        "id": "cohere.command-light-text-v14",
        "knowledge": "2023-08",
        "last_updated": "2023-11-01",
        "limit": {
          "context": 4096,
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
        "name": "Command Light",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-11-01",
        "temperature": true,
        "tool_call": false
      },
      "cohere.command-r-plus-v1:0": {
        "attachment": false,
        "cost": {
          "input": 3,
          "output": 15
        },
        "id": "cohere.command-r-plus-v1:0",
        "knowledge": "2024-04",
        "last_updated": "2024-04-04",
        "limit": {
          "context": 128000,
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
        "name": "Command R+",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-04-04",
        "temperature": true,
        "tool_call": true
      },
      "cohere.command-r-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.5,
          "output": 1.5
        },
        "id": "cohere.command-r-v1:0",
        "knowledge": "2024-04",
        "last_updated": "2024-03-11",
        "limit": {
          "context": 128000,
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
        "name": "Command R",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-03-11",
        "temperature": true,
        "tool_call": true
      },
      "cohere.command-text-v14": {
        "attachment": false,
        "cost": {
          "input": 1.5,
          "output": 2
        },
        "id": "cohere.command-text-v14",
        "knowledge": "2023-08",
        "last_updated": "2023-11-01",
        "limit": {
          "context": 4096,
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
        "name": "Command",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-11-01",
        "temperature": true,
        "tool_call": false
      },
      "deepseek.r1-v1:0": {
        "attachment": false,
        "cost": {
          "input": 1.35,
          "output": 5.4
        },
        "id": "deepseek.r1-v1:0",
        "knowledge": "2024-07",
        "last_updated": "2025-05-29",
        "limit": {
          "context": 128000,
          "output": 32768
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "DeepSeek-R1",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-01-20",
        "temperature": true,
        "tool_call": true
      },
      "deepseek.v3-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.58,
          "output": 1.68
        },
        "id": "deepseek.v3-v1:0",
        "knowledge": "2024-07",
        "last_updated": "2025-09-18",
        "limit": {
          "context": 163840,
          "output": 81920
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "DeepSeek-V3.1",
        "open_weights": true,
        "reasoning": true,
        "release_date": "2025-09-18",
        "temperature": true,
        "tool_call": true
      },
      "meta.llama3-1-70b-instruct-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.72,
          "output": 0.72
        },
        "id": "meta.llama3-1-70b-instruct-v1:0",
        "knowledge": "2023-12",
        "last_updated": "2024-07-23",
        "limit": {
          "context": 128000,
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
        "name": "Llama 3.1 70B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-23",
        "temperature": true,
        "tool_call": true
      },
      "meta.llama3-1-8b-instruct-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.22,
          "output": 0.22
        },
        "id": "meta.llama3-1-8b-instruct-v1:0",
        "knowledge": "2023-12",
        "last_updated": "2024-07-23",
        "limit": {
          "context": 128000,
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
        "name": "Llama 3.1 8B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-23",
        "temperature": true,
        "tool_call": true
      },
      "meta.llama3-2-11b-instruct-v1:0": {
        "attachment": true,
        "cost": {
          "input": 0.16,
          "output": 0.16
        },
        "id": "meta.llama3-2-11b-instruct-v1:0",
        "knowledge": "2023-12",
        "last_updated": "2024-09-25",
        "limit": {
          "context": 128000,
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
        "name": "Llama 3.2 11B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-09-25",
        "temperature": true,
        "tool_call": true
      },
      "meta.llama3-2-1b-instruct-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.1,
          "output": 0.1
        },
        "id": "meta.llama3-2-1b-instruct-v1:0",
        "knowledge": "2023-12",
        "last_updated": "2024-09-25",
        "limit": {
          "context": 131000,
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
        "name": "Llama 3.2 1B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-09-25",
        "temperature": true,
        "tool_call": true
      },
      "meta.llama3-2-3b-instruct-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.15,
          "output": 0.15
        },
        "id": "meta.llama3-2-3b-instruct-v1:0",
        "knowledge": "2023-12",
        "last_updated": "2024-09-25",
        "limit": {
          "context": 131000,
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
        "name": "Llama 3.2 3B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-09-25",
        "temperature": true,
        "tool_call": true
      },
      "meta.llama3-2-90b-instruct-v1:0": {
        "attachment": true,
        "cost": {
          "input": 0.72,
          "output": 0.72
        },
        "id": "meta.llama3-2-90b-instruct-v1:0",
        "knowledge": "2023-12",
        "last_updated": "2024-09-25",
        "limit": {
          "context": 128000,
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
        "name": "Llama 3.2 90B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-09-25",
        "temperature": true,
        "tool_call": true
      },
      "meta.llama3-3-70b-instruct-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.72,
          "output": 0.72
        },
        "id": "meta.llama3-3-70b-instruct-v1:0",
        "knowledge": "2023-12",
        "last_updated": "2024-12-06",
        "limit": {
          "context": 128000,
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
        "name": "Llama 3.3 70B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-12-06",
        "temperature": true,
        "tool_call": true
      },
      "meta.llama3-70b-instruct-v1:0": {
        "attachment": false,
        "cost": {
          "input": 2.65,
          "output": 3.5
        },
        "id": "meta.llama3-70b-instruct-v1:0",
        "knowledge": "2023-12",
        "last_updated": "2024-07-23",
        "limit": {
          "context": 8192,
          "output": 2048
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Llama 3 70B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-23",
        "temperature": true,
        "tool_call": false
      },
      "meta.llama3-8b-instruct-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.3,
          "output": 0.6
        },
        "id": "meta.llama3-8b-instruct-v1:0",
        "knowledge": "2023-03",
        "last_updated": "2024-07-23",
        "limit": {
          "context": 8192,
          "output": 2048
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Llama 3 8B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-23",
        "temperature": true,
        "tool_call": false
      },
      "meta.llama4-maverick-17b-instruct-v1:0": {
        "attachment": true,
        "cost": {
          "input": 0.24,
          "output": 0.97
        },
        "id": "meta.llama4-maverick-17b-instruct-v1:0",
        "knowledge": "2024-08",
        "last_updated": "2025-04-05",
        "limit": {
          "context": 1000000,
          "output": 16384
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
        "name": "Llama 4 Maverick 17B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-04-05",
        "temperature": true,
        "tool_call": true
      },
      "meta.llama4-scout-17b-instruct-v1:0": {
        "attachment": true,
        "cost": {
          "input": 0.17,
          "output": 0.66
        },
        "id": "meta.llama4-scout-17b-instruct-v1:0",
        "knowledge": "2024-08",
        "last_updated": "2025-04-05",
        "limit": {
          "context": 3500000,
          "output": 16384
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
        "name": "Llama 4 Scout 17B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-04-05",
        "temperature": true,
        "tool_call": true
      },
      "qwen.qwen3-235b-a22b-2507-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.22,
          "output": 0.88
        },
        "id": "qwen.qwen3-235b-a22b-2507-v1:0",
        "knowledge": "2024-04",
        "last_updated": "2025-09-18",
        "limit": {
          "context": 262144,
          "output": 131072
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Qwen3 235B A22B 2507",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-09-18",
        "temperature": true,
        "tool_call": true
      },
      "qwen.qwen3-32b-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.15,
          "output": 0.6
        },
        "id": "qwen.qwen3-32b-v1:0",
        "knowledge": "2024-04",
        "last_updated": "2025-09-18",
        "limit": {
          "context": 16384,
          "output": 16384
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Qwen3 32B (dense)",
        "open_weights": true,
        "reasoning": true,
        "release_date": "2025-09-18",
        "temperature": true,
        "tool_call": true
      },
      "qwen.qwen3-coder-30b-a3b-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.15,
          "output": 0.6
        },
        "id": "qwen.qwen3-coder-30b-a3b-v1:0",
        "knowledge": "2024-04",
        "last_updated": "2025-09-18",
        "limit": {
          "context": 262144,
          "output": 131072
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Qwen3 Coder 30B A3B Instruct",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2025-09-18",
        "temperature": true,
        "tool_call": true
      },
      "qwen.qwen3-coder-480b-a35b-v1:0": {
        "attachment": false,
        "cost": {
          "input": 0.22,
          "output": 1.8
        },
        "id": "qwen.qwen3-coder-480b-a35b-v1:0",
        "knowledge": "2024-04",
        "last_updated": "2025-09-18",
        "limit": {
          "context": 131072,
          "output": 65536
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Qwen3 Coder 480B A35B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-09-18",
        "temperature": true,
        "tool_call": true
      }
    },
    "name": "Amazon Bedrock",
    "npm": "@ai-sdk/amazon-bedrock"
  },
  "anthropic": {
    "doc": "https://docs.anthropic.com/en/docs/about-claude/models",
    "env": [
      "ANTHROPIC_API_KEY"
    ],
    "id": "anthropic",
    "models": {
      "claude-3-5-haiku-20241022": {
        "attachment": true,
        "cost": {
          "cache_read": 0.08,
          "cache_write": 1,
          "input": 0.8,
          "output": 4
        },
        "id": "claude-3-5-haiku-20241022",
        "knowledge": "2024-07-31",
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
        "name": "Claude Haiku 3.5",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-10-22",
        "temperature": true,
        "tool_call": true
      },
      "claude-3-5-haiku-latest": {
        "attachment": true,
        "cost": {
          "cache_read": 0.08,
          "cache_write": 1,
          "input": 0.8,
          "output": 4
        },
        "id": "claude-3-5-haiku-latest",
        "knowledge": "2024-07-31",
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
        "name": "Claude Haiku 3.5 (latest)",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-10-22",
        "temperature": true,
        "tool_call": true
      },
      "claude-3-5-sonnet-20240620": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "claude-3-5-sonnet-20240620",
        "knowledge": "2024-04-30",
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
      "claude-3-5-sonnet-20241022": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "claude-3-5-sonnet-20241022",
        "knowledge": "2024-04-30",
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
      "claude-3-7-sonnet-20250219": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "claude-3-7-sonnet-20250219",
        "knowledge": "2024-10-31",
        "last_updated": "2025-02-19",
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
        "name": "Claude Sonnet 3.7",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-02-19",
        "temperature": true,
        "tool_call": true
      },
      "claude-3-7-sonnet-latest": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "claude-3-7-sonnet-latest",
        "knowledge": "2024-10-31",
        "last_updated": "2025-02-19",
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
        "name": "Claude Sonnet 3.7 (latest)",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-02-19",
        "temperature": true,
        "tool_call": true
      },
      "claude-3-haiku-20240307": {
        "attachment": true,
        "cost": {
          "cache_read": 0.03,
          "cache_write": 0.3,
          "input": 0.25,
          "output": 1.25
        },
        "id": "claude-3-haiku-20240307",
        "knowledge": "2023-08-31",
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
      "claude-3-opus-20240229": {
        "attachment": true,
        "cost": {
          "cache_read": 1.5,
          "cache_write": 18.75,
          "input": 15,
          "output": 75
        },
        "id": "claude-3-opus-20240229",
        "knowledge": "2023-08-31",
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
      "claude-3-sonnet-20240229": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 0.3,
          "input": 3,
          "output": 15
        },
        "id": "claude-3-sonnet-20240229",
        "knowledge": "2023-08-31",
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
      "claude-haiku-4-5": {
        "attachment": true,
        "cost": {
          "cache_read": 0.1,
          "cache_write": 1.25,
          "input": 1,
          "output": 5
        },
        "id": "claude-haiku-4-5",
        "knowledge": "2025-02-31",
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
        "name": "Claude Haiku 4.5 (latest)",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-10-15",
        "temperature": true,
        "tool_call": true
      },
      "claude-haiku-4-5-20251001": {
        "attachment": true,
        "cost": {
          "cache_read": 0.1,
          "cache_write": 1.25,
          "input": 1,
          "output": 5
        },
        "id": "claude-haiku-4-5-20251001",
        "knowledge": "2025-02-31",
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
      "claude-opus-4-0": {
        "attachment": true,
        "cost": {
          "cache_read": 1.5,
          "cache_write": 18.75,
          "input": 15,
          "output": 75
        },
        "id": "claude-opus-4-0",
        "knowledge": "2025-03-31",
        "last_updated": "2025-05-22",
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
        "name": "Claude Opus 4 (latest)",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-05-22",
        "temperature": true,
        "tool_call": true
      },
      "claude-opus-4-1": {
        "attachment": true,
        "cost": {
          "cache_read": 1.5,
          "cache_write": 18.75,
          "input": 15,
          "output": 75
        },
        "id": "claude-opus-4-1",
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
        "name": "Claude Opus 4.1 (latest)",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-08-05",
        "temperature": true,
        "tool_call": true
      },
      "claude-opus-4-1-20250805": {
        "attachment": true,
        "cost": {
          "cache_read": 1.5,
          "cache_write": 18.75,
          "input": 15,
          "output": 75
        },
        "id": "claude-opus-4-1-20250805",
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
      "claude-opus-4-20250514": {
        "attachment": true,
        "cost": {
          "cache_read": 1.5,
          "cache_write": 18.75,
          "input": 15,
          "output": 75
        },
        "id": "claude-opus-4-20250514",
        "knowledge": "2025-03-31",
        "last_updated": "2025-05-22",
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
        "name": "Claude Opus 4",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-05-22",
        "temperature": true,
        "tool_call": true
      },
      "claude-sonnet-4-0": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "claude-sonnet-4-0",
        "knowledge": "2025-03-31",
        "last_updated": "2025-05-22",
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
        "name": "Claude Sonnet 4 (latest)",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-05-22",
        "temperature": true,
        "tool_call": true
      },
      "claude-sonnet-4-20250514": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "claude-sonnet-4-20250514",
        "knowledge": "2025-03-31",
        "last_updated": "2025-05-22",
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
        "name": "Claude Sonnet 4",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-05-22",
        "temperature": true,
        "tool_call": true
      },
      "claude-sonnet-4-5": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "claude-sonnet-4-5",
        "knowledge": "2025-07-31",
        "last_updated": "2025-09-29",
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
        "name": "Claude Sonnet 4.5 (latest)",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-09-29",
        "temperature": true,
        "tool_call": true
      },
      "claude-sonnet-4-5-20250929": {
        "attachment": true,
        "cost": {
          "cache_read": 0.3,
          "cache_write": 3.75,
          "input": 3,
          "output": 15
        },
        "id": "claude-sonnet-4-5-20250929",
        "knowledge": "2025-07-31",
        "last_updated": "2025-09-29",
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
        "name": "Claude Sonnet 4.5",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-09-29",
        "temperature": true,
        "tool_call": true
      }
    },
    "name": "Anthropic",
    "npm": "@ai-sdk/anthropic"
  },
  "azure": {
    "doc": "https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/models",
    "env": [
      "AZURE_RESOURCE_NAME",
      "AZURE_API_KEY"
    ],
    "id": "azure",
    "models": {
      "codex-mini": {
        "attachment": true,
        "cost": {
          "cache_read": 0.375,
          "input": 1.5,
          "output": 6
        },
        "id": "codex-mini",
        "knowledge": "2024-04",
        "last_updated": "2025-05-16",
        "limit": {
          "context": 200000,
          "output": 100000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Codex Mini",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-05-16",
        "temperature": false,
        "tool_call": true
      },
      "gpt-3.5-turbo-0125": {
        "attachment": false,
        "cost": {
          "input": 0.5,
          "output": 1.5
        },
        "id": "gpt-3.5-turbo-0125",
        "knowledge": "2021-08",
        "last_updated": "2024-01-25",
        "limit": {
          "context": 16384,
          "output": 16384
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "GPT-3.5 Turbo 0125",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-01-25",
        "temperature": true,
        "tool_call": false
      },
      "gpt-3.5-turbo-0301": {
        "attachment": false,
        "cost": {
          "input": 1.5,
          "output": 2
        },
        "id": "gpt-3.5-turbo-0301",
        "knowledge": "2021-08",
        "last_updated": "2023-03-01",
        "limit": {
          "context": 4096,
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
        "name": "GPT-3.5 Turbo 0301",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2023-03-01",
        "temperature": true,
        "tool_call": false
      },
      "gpt-3.5-turbo-0613": {
        "attachment": false,
        "cost": {
          "input": 3,
          "output": 4
        },
        "id": "gpt-3.5-turbo-0613",
        "knowledge": "2021-08",
        "last_updated": "2023-06-13",
        "limit": {
          "context": 16384,
          "output": 16384
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "GPT-3.5 Turbo 0613",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2023-06-13",
        "temperature": true,
        "tool_call": false
      },
      "gpt-3.5-turbo-1106": {
        "attachment": false,
        "cost": {
          "input": 1,
          "output": 2
        },
        "id": "gpt-3.5-turbo-1106",
        "knowledge": "2021-08",
        "last_updated": "2023-11-06",
        "limit": {
          "context": 16384,
          "output": 16384
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "GPT-3.5 Turbo 1106",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2023-11-06",
        "temperature": true,
        "tool_call": false
      },
      "gpt-3.5-turbo-instruct": {
        "attachment": false,
        "cost": {
          "input": 1.5,
          "output": 2
        },
        "id": "gpt-3.5-turbo-instruct",
        "knowledge": "2021-08",
        "last_updated": "2023-09-21",
        "limit": {
          "context": 4096,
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
        "name": "GPT-3.5 Turbo Instruct",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2023-09-21",
        "temperature": true,
        "tool_call": false
      },
      "gpt-4": {
        "attachment": false,
        "cost": {
          "input": 60,
          "output": 120
        },
        "id": "gpt-4",
        "knowledge": "2023-11",
        "last_updated": "2023-03-14",
        "limit": {
          "context": 8192,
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
        "name": "GPT-4",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2023-03-14",
        "temperature": true,
        "tool_call": true
      },
      "gpt-4-32k": {
        "attachment": false,
        "cost": {
          "input": 60,
          "output": 120
        },
        "id": "gpt-4-32k",
        "knowledge": "2023-11",
        "last_updated": "2023-03-14",
        "limit": {
          "context": 32768,
          "output": 32768
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "GPT-4 32K",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2023-03-14",
        "temperature": true,
        "tool_call": true
      },
      "gpt-4-turbo": {
        "attachment": true,
        "cost": {
          "input": 10,
          "output": 30
        },
        "id": "gpt-4-turbo",
        "knowledge": "2023-11",
        "last_updated": "2024-04-09",
        "limit": {
          "context": 128000,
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
        "name": "GPT-4 Turbo",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2023-11-06",
        "temperature": true,
        "tool_call": true
      },
      "gpt-4-turbo-vision": {
        "attachment": true,
        "cost": {
          "input": 10,
          "output": 30
        },
        "id": "gpt-4-turbo-vision",
        "knowledge": "2023-11",
        "last_updated": "2024-04-09",
        "limit": {
          "context": 128000,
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
        "name": "GPT-4 Turbo Vision",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2023-11-06",
        "temperature": true,
        "tool_call": true
      },
      "gpt-4.1": {
        "attachment": true,
        "cost": {
          "cache_read": 0.5,
          "input": 2,
          "output": 8
        },
        "id": "gpt-4.1",
        "knowledge": "2024-05",
        "last_updated": "2025-04-14",
        "limit": {
          "context": 1047576,
          "output": 32768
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
        "name": "GPT-4.1",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2025-04-14",
        "temperature": true,
        "tool_call": true
      },
      "gpt-4.1-mini": {
        "attachment": true,
        "cost": {
          "cache_read": 0.1,
          "input": 0.4,
          "output": 1.6
        },
        "id": "gpt-4.1-mini",
        "knowledge": "2024-05",
        "last_updated": "2025-04-14",
        "limit": {
          "context": 1047576,
          "output": 32768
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
        "name": "GPT-4.1 mini",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2025-04-14",
        "temperature": true,
        "tool_call": true
      },
      "gpt-4.1-nano": {
        "attachment": true,
        "cost": {
          "cache_read": 0.03,
          "input": 0.1,
          "output": 0.4
        },
        "id": "gpt-4.1-nano",
        "knowledge": "2024-05",
        "last_updated": "2025-04-14",
        "limit": {
          "context": 1047576,
          "output": 32768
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
        "name": "GPT-4.1 nano",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2025-04-14",
        "temperature": true,
        "tool_call": true
      },
      "gpt-4o": {
        "attachment": true,
        "cost": {
          "cache_read": 1.25,
          "input": 2.5,
          "output": 10
        },
        "id": "gpt-4o",
        "knowledge": "2023-09",
        "last_updated": "2024-05-13",
        "limit": {
          "context": 128000,
          "output": 16384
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
        "name": "GPT-4o",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-05-13",
        "temperature": true,
        "tool_call": true
      },
      "gpt-4o-mini": {
        "attachment": true,
        "cost": {
          "cache_read": 0.08,
          "input": 0.15,
          "output": 0.6
        },
        "id": "gpt-4o-mini",
        "knowledge": "2023-09",
        "last_updated": "2024-07-18",
        "limit": {
          "context": 128000,
          "output": 16384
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
        "name": "GPT-4o mini",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2024-07-18",
        "temperature": true,
        "tool_call": true
      },
      "gpt-5": {
        "attachment": true,
        "cost": {
          "cache_read": 0.13,
          "input": 1.25,
          "output": 10
        },
        "id": "gpt-5",
        "knowledge": "2024-09-30",
        "last_updated": "2025-08-07",
        "limit": {
          "context": 272000,
          "output": 128000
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
        "name": "GPT-5",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-08-07",
        "temperature": false,
        "tool_call": true
      },
      "gpt-5-chat": {
        "attachment": true,
        "cost": {
          "cache_read": 0.13,
          "input": 1.25,
          "output": 10
        },
        "id": "gpt-5-chat",
        "knowledge": "2024-10-24",
        "last_updated": "2025-08-07",
        "limit": {
          "context": 128000,
          "output": 16384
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
        "name": "GPT-5 Chat",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-08-07",
        "temperature": false,
        "tool_call": false
      },
      "gpt-5-codex": {
        "attachment": false,
        "cost": {
          "cache_read": 0.13,
          "input": 1.25,
          "output": 10
        },
        "id": "gpt-5-codex",
        "knowledge": "2024-09-30",
        "last_updated": "2025-09-15",
        "limit": {
          "context": 400000,
          "output": 128000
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
        "name": "GPT-5-Codex",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-09-15",
        "temperature": false,
        "tool_call": true
      },
      "gpt-5-mini": {
        "attachment": true,
        "cost": {
          "cache_read": 0.03,
          "input": 0.25,
          "output": 2
        },
        "id": "gpt-5-mini",
        "knowledge": "2024-05-30",
        "last_updated": "2025-08-07",
        "limit": {
          "context": 272000,
          "output": 128000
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
        "name": "GPT-5 Mini",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-08-07",
        "temperature": false,
        "tool_call": true
      },
      "gpt-5-nano": {
        "attachment": true,
        "cost": {
          "cache_read": 0.01,
          "input": 0.05,
          "output": 0.4
        },
        "id": "gpt-5-nano",
        "knowledge": "2024-05-30",
        "last_updated": "2025-08-07",
        "limit": {
          "context": 272000,
          "output": 128000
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
        "name": "GPT-5 Nano",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-08-07",
        "temperature": false,
        "tool_call": true
      },
      "o1": {
        "attachment": false,
        "cost": {
          "cache_read": 7.5,
          "input": 15,
          "output": 60
        },
        "id": "o1",
        "knowledge": "2023-09",
        "last_updated": "2024-12-05",
        "limit": {
          "context": 200000,
          "output": 100000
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
        "name": "o1",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2024-12-05",
        "temperature": false,
        "tool_call": true
      },
      "o1-mini": {
        "attachment": false,
        "cost": {
          "cache_read": 0.55,
          "input": 1.1,
          "output": 4.4
        },
        "id": "o1-mini",
        "knowledge": "2023-09",
        "last_updated": "2024-09-12",
        "limit": {
          "context": 128000,
          "output": 65536
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "o1-mini",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2024-09-12",
        "temperature": false,
        "tool_call": true
      },
      "o1-preview": {
        "attachment": false,
        "cost": {
          "cache_read": 8.25,
          "input": 16.5,
          "output": 66
        },
        "id": "o1-preview",
        "knowledge": "2023-09",
        "last_updated": "2024-09-12",
        "limit": {
          "context": 128000,
          "output": 32768
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "o1-preview",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2024-09-12",
        "temperature": false,
        "tool_call": true
      },
      "o3": {
        "attachment": true,
        "cost": {
          "cache_read": 0.5,
          "input": 2,
          "output": 8
        },
        "id": "o3",
        "knowledge": "2024-05",
        "last_updated": "2025-04-16",
        "limit": {
          "context": 200000,
          "output": 100000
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
        "name": "o3",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-04-16",
        "temperature": false,
        "tool_call": true
      },
      "o3-mini": {
        "attachment": false,
        "cost": {
          "cache_read": 0.55,
          "input": 1.1,
          "output": 4.4
        },
        "id": "o3-mini",
        "knowledge": "2024-05",
        "last_updated": "2025-01-29",
        "limit": {
          "context": 200000,
          "output": 100000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "o3-mini",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2024-12-20",
        "temperature": false,
        "tool_call": true
      },
      "o4-mini": {
        "attachment": true,
        "cost": {
          "cache_read": 0.28,
          "input": 1.1,
          "output": 4.4
        },
        "id": "o4-mini",
        "knowledge": "2024-05",
        "last_updated": "2025-04-16",
        "limit": {
          "context": 200000,
          "output": 100000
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
        "name": "o4-mini",
        "open_weights": false,
        "reasoning": true,
        "release_date": "2025-04-16",
        "temperature": false,
        "tool_call": true
      }
    },
    "name": "Azure",
    "npm": "@ai-sdk/azure"
  },
  "baseten": {
    "api": "https://inference.baseten.co/v1",
    "doc": "https://docs.baseten.co/development/model-apis/overview",
    "env": [
      "BASETEN_API_KEY"
    ],
    "id": "baseten",
    "models": {
      "Qwen/Qwen3-Coder-480B-A35B-Instruct": {
        "attachment": false,
        "cost": {
          "input": 0.38,
          "output": 1.53
        },
        "id": "Qwen/Qwen3-Coder-480B-A35B-Instruct",
        "knowledge": "2025-04",
        "last_updated": "2025-07-23",
        "limit": {
          "context": 262144,
          "output": 66536
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Qwen3 Coder 480B A35B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-07-23",
        "temperature": true,
        "tool_call": true
      },
      "moonshotai/Kimi-K2-Instruct-0905": {
        "attachment": false,
        "cost": {
          "input": 0.6,
          "output": 2.5
        },
        "id": "moonshotai/Kimi-K2-Instruct-0905",
        "knowledge": "2025-08",
        "last_updated": "2025-09-05",
        "limit": {
          "context": 262144,
          "output": 262144
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Kimi K2 Instruct 0905",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-09-05",
        "temperature": true,
        "tool_call": true
      },
      "zai-org/GLM-4.6": {
        "attachment": false,
        "cost": {
          "input": 0.6,
          "output": 2.2
        },
        "id": "zai-org/GLM-4.6",
        "knowledge": "2025-08",
        "last_updated": "2025-16-09",
        "limit": {
          "context": 200000,
          "output": 200000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "GLM 4.6",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-16-09",
        "temperature": true,
        "tool_call": true
      }
    },
    "name": "Baseten",
    "npm": "@ai-sdk/openai-compatible"
  },
  "cerebras": {
    "doc": "https://inference-docs.cerebras.ai/models/overview",
    "env": [
      "CEREBRAS_API_KEY"
    ],
    "id": "cerebras",
    "models": {
      "gpt-oss-120b": {
        "attachment": false,
        "cost": {
          "input": 0.25,
          "output": 0.69
        },
        "id": "gpt-oss-120b",
        "last_updated": "2025-08-05",
        "limit": {
          "context": 131072,
          "output": 32768
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "GPT OSS 120B",
        "open_weights": true,
        "reasoning": true,
        "release_date": "2025-08-05",
        "temperature": true,
        "tool_call": true
      },
      "qwen-3-235b-a22b-instruct-2507": {
        "attachment": false,
        "cost": {
          "input": 0.6,
          "output": 1.2
        },
        "id": "qwen-3-235b-a22b-instruct-2507",
        "knowledge": "2025-04",
        "last_updated": "2025-07-22",
        "limit": {
          "context": 131000,
          "output": 32000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Qwen 3 235B Instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-07-22",
        "temperature": true,
        "tool_call": true
      },
      "qwen-3-coder-480b": {
        "attachment": false,
        "cost": {
          "input": 2,
          "output": 2
        },
        "id": "qwen-3-coder-480b",
        "knowledge": "2025-04",
        "last_updated": "2025-07-23",
        "limit": {
          "context": 131000,
          "output": 32000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Qwen 3 Coder 480B",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-07-23",
        "temperature": true,
        "tool_call": true
      },
      "zai-glm-4.6": {
        "attachment": false,
        "cost": {
          "cache_read": 0,
          "cache_write": 0,
          "input": 0,
          "output": 0
        },
        "id": "zai-glm-4.6",
        "last_updated": "2025-11-05",
        "limit": {
          "context": 131072,
          "output": 40960
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "Z.AI GLM-4.6",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-11-05",
        "temperature": true,
        "tool_call": true
      }
    },
    "name": "Cerebras",
    "npm": "@ai-sdk/cerebras"
  },
  "cloudflare-workers-ai": {
    "doc": "https://developers.cloudflare.com/workers-ai/models/",
    "env": [
      "CLOUDFLARE_ACCOUNT_ID",
      "CLOUDFLARE_API_KEY"
    ],
    "id": "cloudflare-workers-ai",
    "models": {
      "aura-1": {
        "attachment": false,
        "cost": {
          "input": 0.015,
          "output": 0.015
        },
        "id": "aura-1",
        "last_updated": "2025-07-07",
        "limit": {
          "context": 0,
          "output": 0
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "audio"
          ]
        },
        "name": "@cf/deepgram/aura-1",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-08-27",
        "temperature": false,
        "tool_call": false
      },
      "bart-large-cnn": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "bart-large-cnn",
        "last_updated": "2024-02-13",
        "limit": {
          "context": 0,
          "output": 0
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/facebook/bart-large-cnn",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2022-03-02",
        "temperature": false,
        "tool_call": false
      },
      "deepseek-coder-6.7b-base-awq": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "deepseek-coder-6.7b-base-awq",
        "last_updated": "2023-11-09",
        "limit": {
          "context": 4096,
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
        "name": "@hf/thebloke/deepseek-coder-6.7b-base-awq",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-11-05",
        "temperature": true,
        "tool_call": true
      },
      "deepseek-coder-6.7b-instruct-awq": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "deepseek-coder-6.7b-instruct-awq",
        "last_updated": "2023-11-13",
        "limit": {
          "context": 4096,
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
        "name": "@hf/thebloke/deepseek-coder-6.7b-instruct-awq",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-11-05",
        "temperature": true,
        "tool_call": true
      },
      "deepseek-math-7b-instruct": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "deepseek-math-7b-instruct",
        "last_updated": "2024-02-06",
        "limit": {
          "context": 4096,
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
        "name": "@cf/deepseek-ai/deepseek-math-7b-instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-02-05",
        "temperature": true,
        "tool_call": true
      },
      "deepseek-r1-distill-qwen-32b": {
        "attachment": false,
        "cost": {
          "input": 0.5,
          "output": 4.88
        },
        "id": "deepseek-r1-distill-qwen-32b",
        "last_updated": "2025-02-24",
        "limit": {
          "context": 80000,
          "output": 80000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/deepseek-ai/deepseek-r1-distill-qwen-32b",
        "open_weights": true,
        "reasoning": true,
        "release_date": "2025-01-20",
        "temperature": true,
        "tool_call": true
      },
      "discolm-german-7b-v1-awq": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "discolm-german-7b-v1-awq",
        "last_updated": "2024-01-24",
        "limit": {
          "context": 4096,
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
        "name": "@cf/thebloke/discolm-german-7b-v1-awq",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-01-18",
        "temperature": true,
        "tool_call": true
      },
      "dreamshaper-8-lcm": {
        "attachment": true,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "dreamshaper-8-lcm",
        "last_updated": "2023-12-07",
        "limit": {
          "context": 0,
          "output": 0
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "image"
          ]
        },
        "name": "@cf/lykon/dreamshaper-8-lcm",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-12-06",
        "temperature": false,
        "tool_call": false
      },
      "falcon-7b-instruct": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "falcon-7b-instruct",
        "last_updated": "2024-10-12",
        "limit": {
          "context": 4096,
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
        "name": "@cf/tiiuae/falcon-7b-instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-04-25",
        "temperature": true,
        "tool_call": true
      },
      "flux-1-schnell": {
        "attachment": false,
        "cost": {
          "input": 5.3e-05,
          "output": 0.00011
        },
        "id": "flux-1-schnell",
        "last_updated": "2024-08-16",
        "limit": {
          "context": 2048,
          "output": 0
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "image"
          ]
        },
        "name": "@cf/black-forest-labs/flux-1-schnell",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-31",
        "temperature": false,
        "tool_call": false
      },
      "gemma-2b-it-lora": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "gemma-2b-it-lora",
        "last_updated": "2024-04-02",
        "limit": {
          "context": 8192,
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
        "name": "@cf/google/gemma-2b-it-lora",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-04-02",
        "temperature": true,
        "tool_call": true
      },
      "gemma-3-12b-it": {
        "attachment": false,
        "cost": {
          "input": 0.35,
          "output": 0.56
        },
        "id": "gemma-3-12b-it",
        "last_updated": "2025-03-21",
        "limit": {
          "context": 80000,
          "output": 80000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/google/gemma-3-12b-it",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-03-01",
        "temperature": true,
        "tool_call": true
      },
      "gemma-7b-it": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "gemma-7b-it",
        "last_updated": "2024-08-14",
        "limit": {
          "context": 8192,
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
        "name": "@hf/google/gemma-7b-it",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-02-13",
        "temperature": true,
        "tool_call": true
      },
      "gemma-7b-it-lora": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "gemma-7b-it-lora",
        "last_updated": "2024-04-02",
        "limit": {
          "context": 3500,
          "output": 3500
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/google/gemma-7b-it-lora",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-04-02",
        "temperature": true,
        "tool_call": true
      },
      "gpt-oss-120b": {
        "attachment": false,
        "cost": {
          "input": 0.35,
          "output": 0.75
        },
        "id": "gpt-oss-120b",
        "last_updated": "2025-08-14",
        "limit": {
          "context": 128000,
          "output": 128000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/openai/gpt-oss-120b",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-08-04",
        "temperature": false,
        "tool_call": false
      },
      "gpt-oss-20b": {
        "attachment": false,
        "cost": {
          "input": 0.2,
          "output": 0.3
        },
        "id": "gpt-oss-20b",
        "last_updated": "2025-08-14",
        "limit": {
          "context": 128000,
          "output": 128000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/openai/gpt-oss-20b",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-08-04",
        "temperature": false,
        "tool_call": false
      },
      "hermes-2-pro-mistral-7b": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "hermes-2-pro-mistral-7b",
        "last_updated": "2024-09-08",
        "limit": {
          "context": 24000,
          "output": 24000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@hf/nousresearch/hermes-2-pro-mistral-7b",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-03-11",
        "temperature": true,
        "tool_call": true
      },
      "llama-2-13b-chat-awq": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "llama-2-13b-chat-awq",
        "last_updated": "2023-11-09",
        "limit": {
          "context": 4096,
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
        "name": "@hf/thebloke/llama-2-13b-chat-awq",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-09-19",
        "temperature": true,
        "tool_call": true
      },
      "llama-2-7b-chat-fp16": {
        "attachment": false,
        "cost": {
          "input": 0.56,
          "output": 6.67
        },
        "id": "llama-2-7b-chat-fp16",
        "last_updated": "2023-07-26",
        "limit": {
          "context": 4096,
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
        "name": "@cf/meta/llama-2-7b-chat-fp16",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-07-26",
        "temperature": true,
        "tool_call": true
      },
      "llama-2-7b-chat-hf-lora": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "llama-2-7b-chat-hf-lora",
        "last_updated": "2024-04-17",
        "limit": {
          "context": 8192,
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
        "name": "@cf/meta-llama/llama-2-7b-chat-hf-lora",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-07-13",
        "temperature": true,
        "tool_call": true
      },
      "llama-2-7b-chat-int8": {
        "attachment": false,
        "cost": {
          "input": 0.556,
          "output": 6.667
        },
        "id": "llama-2-7b-chat-int8",
        "last_updated": "2023-09-25",
        "limit": {
          "context": 8192,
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
        "name": "@cf/meta/llama-2-7b-chat-int8",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-09-25",
        "temperature": true,
        "tool_call": true
      },
      "llama-3-8b-instruct": {
        "attachment": false,
        "cost": {
          "input": 0.28,
          "output": 0.83
        },
        "id": "llama-3-8b-instruct",
        "last_updated": "2025-06-19",
        "limit": {
          "context": 7968,
          "output": 7968
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/llama-3-8b-instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-04-17",
        "temperature": true,
        "tool_call": true
      },
      "llama-3-8b-instruct-awq": {
        "attachment": false,
        "cost": {
          "input": 0.12,
          "output": 0.27
        },
        "id": "llama-3-8b-instruct-awq",
        "last_updated": "2024-05-09",
        "limit": {
          "context": 8192,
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
        "name": "@cf/meta/llama-3-8b-instruct-awq",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-05-09",
        "temperature": true,
        "tool_call": true
      },
      "llama-3.1-70b-instruct": {
        "attachment": false,
        "cost": {
          "input": 0.293,
          "output": 2.253
        },
        "id": "llama-3.1-70b-instruct",
        "last_updated": "2024-12-15",
        "limit": {
          "context": 24000,
          "output": 24000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/llama-3.1-70b-instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-16",
        "temperature": true,
        "tool_call": true
      },
      "llama-3.1-8b-instruct": {
        "attachment": false,
        "cost": {
          "input": 0.28,
          "output": 0.83
        },
        "id": "llama-3.1-8b-instruct",
        "last_updated": "2024-09-25",
        "limit": {
          "context": 7968,
          "output": 7968
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/llama-3.1-8b-instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-18",
        "temperature": true,
        "tool_call": true
      },
      "llama-3.1-8b-instruct-awq": {
        "attachment": false,
        "cost": {
          "input": 0.12,
          "output": 0.27
        },
        "id": "llama-3.1-8b-instruct-awq",
        "last_updated": "2024-07-25",
        "limit": {
          "context": 8192,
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
        "name": "@cf/meta/llama-3.1-8b-instruct-awq",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-25",
        "temperature": true,
        "tool_call": true
      },
      "llama-3.1-8b-instruct-fast": {
        "attachment": false,
        "cost": {
          "input": 0.045,
          "output": 0.384
        },
        "id": "llama-3.1-8b-instruct-fast",
        "last_updated": "2024-09-25",
        "limit": {
          "context": 128000,
          "output": 128000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/llama-3.1-8b-instruct-fast",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-18",
        "temperature": true,
        "tool_call": true
      },
      "llama-3.1-8b-instruct-fp8": {
        "attachment": false,
        "cost": {
          "input": 0.15,
          "output": 0.29
        },
        "id": "llama-3.1-8b-instruct-fp8",
        "last_updated": "2024-07-25",
        "limit": {
          "context": 32000,
          "output": 32000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/llama-3.1-8b-instruct-fp8",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-25",
        "temperature": true,
        "tool_call": true
      },
      "llama-3.2-11b-vision-instruct": {
        "attachment": false,
        "cost": {
          "input": 0.049,
          "output": 0.68
        },
        "id": "llama-3.2-11b-vision-instruct",
        "last_updated": "2024-12-04",
        "limit": {
          "context": 128000,
          "output": 128000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/llama-3.2-11b-vision-instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-09-18",
        "temperature": true,
        "tool_call": true
      },
      "llama-3.2-1b-instruct": {
        "attachment": false,
        "cost": {
          "input": 0.027,
          "output": 0.2
        },
        "id": "llama-3.2-1b-instruct",
        "last_updated": "2024-10-24",
        "limit": {
          "context": 60000,
          "output": 60000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/llama-3.2-1b-instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-09-18",
        "temperature": true,
        "tool_call": true
      },
      "llama-3.2-3b-instruct": {
        "attachment": false,
        "cost": {
          "input": 0.051,
          "output": 0.34
        },
        "id": "llama-3.2-3b-instruct",
        "last_updated": "2024-10-24",
        "limit": {
          "context": 128000,
          "output": 128000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/llama-3.2-3b-instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-09-18",
        "temperature": true,
        "tool_call": true
      },
      "llama-3.3-70b-instruct-fp8-fast": {
        "attachment": false,
        "cost": {
          "input": 0.29,
          "output": 2.25
        },
        "id": "llama-3.3-70b-instruct-fp8-fast",
        "last_updated": "2024-12-06",
        "limit": {
          "context": 24000,
          "output": 24000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/llama-3.3-70b-instruct-fp8-fast",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-12-06",
        "temperature": true,
        "tool_call": true
      },
      "llama-4-scout-17b-16e-instruct": {
        "attachment": false,
        "cost": {
          "input": 0.27,
          "output": 0.85
        },
        "id": "llama-4-scout-17b-16e-instruct",
        "last_updated": "2025-05-23",
        "limit": {
          "context": 131000,
          "output": 131000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/llama-4-scout-17b-16e-instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-04-02",
        "temperature": true,
        "tool_call": true
      },
      "llama-guard-3-8b": {
        "attachment": false,
        "cost": {
          "input": 0.48,
          "output": 0.03
        },
        "id": "llama-guard-3-8b",
        "last_updated": "2024-10-11",
        "limit": {
          "context": 0,
          "output": 0
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/llama-guard-3-8b",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-22",
        "temperature": true,
        "tool_call": false
      },
      "llamaguard-7b-awq": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "llamaguard-7b-awq",
        "last_updated": "2023-12-11",
        "limit": {
          "context": 4096,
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
        "name": "@hf/thebloke/llamaguard-7b-awq",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-12-11",
        "temperature": true,
        "tool_call": true
      },
      "llava-1.5-7b-hf": {
        "attachment": true,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "llava-1.5-7b-hf",
        "last_updated": "2025-06-06",
        "limit": {
          "context": 0,
          "output": 0
        },
        "modalities": {
          "input": [
            "image",
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/llava-hf/llava-1.5-7b-hf",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-12-05",
        "temperature": true,
        "tool_call": false
      },
      "lucid-origin": {
        "attachment": false,
        "cost": {
          "input": 0.007,
          "output": 0.007
        },
        "id": "lucid-origin",
        "last_updated": "2025-08-05",
        "limit": {
          "context": 0,
          "output": 0
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "image"
          ]
        },
        "name": "@cf/leonardo/lucid-origin",
        "open_weights": false,
        "reasoning": false,
        "release_date": "2025-08-25",
        "temperature": false,
        "tool_call": false
      },
      "m2m100-1.2b": {
        "attachment": false,
        "cost": {
          "input": 0.34,
          "output": 0.34
        },
        "id": "m2m100-1.2b",
        "last_updated": "2023-11-16",
        "limit": {
          "context": 0,
          "output": 0
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/meta/m2m100-1.2b",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2022-03-02",
        "temperature": false,
        "tool_call": false
      },
      "melotts": {
        "attachment": true,
        "cost": {
          "input": 0.0002,
          "output": 0
        },
        "id": "melotts",
        "last_updated": "2024-07-19",
        "limit": {
          "context": 0,
          "output": 0
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "audio"
          ]
        },
        "name": "@cf/myshell-ai/melotts",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-07-19",
        "temperature": false,
        "tool_call": false
      },
      "mistral-7b-instruct-v0.1": {
        "attachment": false,
        "cost": {
          "input": 0.11,
          "output": 0.19
        },
        "id": "mistral-7b-instruct-v0.1",
        "last_updated": "2025-07-24",
        "limit": {
          "context": 2824,
          "output": 2824
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/mistral/mistral-7b-instruct-v0.1",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-09-27",
        "temperature": true,
        "tool_call": true
      },
      "mistral-7b-instruct-v0.1-awq": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "mistral-7b-instruct-v0.1-awq",
        "last_updated": "2023-11-09",
        "limit": {
          "context": 4096,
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
        "name": "@hf/thebloke/mistral-7b-instruct-v0.1-awq",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-09-27",
        "temperature": true,
        "tool_call": true
      },
      "mistral-7b-instruct-v0.2": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "mistral-7b-instruct-v0.2",
        "last_updated": "2025-07-24",
        "limit": {
          "context": 3072,
          "output": 3072
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@hf/mistral/mistral-7b-instruct-v0.2",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-12-11",
        "temperature": true,
        "tool_call": true
      },
      "mistral-7b-instruct-v0.2-lora": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "mistral-7b-instruct-v0.2-lora",
        "last_updated": "2024-04-01",
        "limit": {
          "context": 15000,
          "output": 15000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/mistral/mistral-7b-instruct-v0.2-lora",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-04-01",
        "temperature": true,
        "tool_call": true
      },
      "mistral-small-3.1-24b-instruct": {
        "attachment": false,
        "cost": {
          "input": 0.35,
          "output": 0.56
        },
        "id": "mistral-small-3.1-24b-instruct",
        "last_updated": "2025-07-28",
        "limit": {
          "context": 128000,
          "output": 128000
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/mistralai/mistral-small-3.1-24b-instruct",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-03-11",
        "temperature": true,
        "tool_call": true
      },
      "neural-chat-7b-v3-1-awq": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "neural-chat-7b-v3-1-awq",
        "last_updated": "2023-11-17",
        "limit": {
          "context": 4096,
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
        "name": "@hf/thebloke/neural-chat-7b-v3-1-awq",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-11-15",
        "temperature": true,
        "tool_call": true
      },
      "nova-3": {
        "attachment": false,
        "cost": {
          "input": 0.0052,
          "output": 0.0052
        },
        "id": "nova-3",
        "last_updated": "2025-07-08",
        "limit": {
          "context": 0,
          "output": 0
        },
        "modalities": {
          "input": [
            "audio"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/deepgram/nova-3",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2025-06-05",
        "temperature": false,
        "tool_call": false
      },
      "openchat-3.5-0106": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "openchat-3.5-0106",
        "last_updated": "2024-05-18",
        "limit": {
          "context": 8192,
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
        "name": "@cf/openchat/openchat-3.5-0106",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2024-01-07",
        "temperature": true,
        "tool_call": true
      },
      "openhermes-2.5-mistral-7b-awq": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "openhermes-2.5-mistral-7b-awq",
        "last_updated": "2023-11-09",
        "limit": {
          "context": 4096,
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
        "name": "@hf/thebloke/openhermes-2.5-mistral-7b-awq",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-11-02",
        "temperature": true,
        "tool_call": true
      },
      "phi-2": {
        "attachment": false,
        "cost": {
          "input": 0,
          "output": 0
        },
        "id": "phi-2",
        "last_updated": "2024-04-29",
        "limit": {
          "context": 2048,
          "output": 2048
        },
        "modalities": {
          "input": [
            "text"
          ],
          "output": [
            "text"
          ]
        },
        "name": "@cf/microsoft/phi-2",
        "open_weights": true,
        "reasoning": false,
        "release_date": "2023-12-13",
        "temperature": true,
        "tool_call": true
      },
      "phoenix-1.0": {
        "attachment": false,
  

... [Content truncated - file is very large]
```

---

## High-Level Overview

This is a `.json` file containing 14799 lines of content.

---

## Usage & Examples

This is a configuration file. Parse using appropriate libraries.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
