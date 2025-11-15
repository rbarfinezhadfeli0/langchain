# Documentation: responses.json

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/specifications/responses.json`
- **Type**: .json
- **Size**: 2682 bytes
- **Lines**: 87

## Original Source

```json
[
    {
      "name": "updated structured response",
      "responseFormat": [
        {
          "title": "role_schema_structured_output",
          "type": "object",
          "properties": {
            "name": { "type": "string" },
            "role": { "type": "string" }
          },
          "required": ["name", "role"]
        },
        {
          "title": "department_schema_structured_output",
          "type": "object",
          "properties": {
            "name": { "type": "string" },
            "department": { "type": "string" }
          },
          "required": ["name", "department"]
        }
      ],
      "assertionsByInvocation": [
        {
          "prompt": "What is the role of Sabine?",
          "toolsWithExpectedCalls": {
            "getEmployeeRole": 1,
            "getEmployeeDepartment": 0
          },
          "expectedLastMessage": "Returning structured response: {'name': 'Sabine', 'role': 'Developer'}",
          "expectedStructuredResponse": { "name": "Sabine", "role": "Developer" },
          "llmRequestCount": 2
        },
        {
          "prompt": "In which department does Henrik work?",
          "toolsWithExpectedCalls": {
            "getEmployeeRole": 1,
            "getEmployeeDepartment": 1
          },
          "expectedLastMessage": "Returning structured response: {'name': 'Henrik', 'department': 'IT'}",
          "expectedStructuredResponse": { "name": "Henrik", "department": "IT" },
          "llmRequestCount": 4
        }
      ]
    },
    {
      "name": "asking for information that does not fit into the response format",
      "responseFormat": [
        {
          "schema": {
            "type": "object",
            "properties": {
              "name": { "type": "string" },
              "role": { "type": "string" }
            },
            "required": ["name", "role"]
          }
        },
        {
          "schema": {
            "type": "object",
            "properties": {
              "name": { "type": "string" },
              "department": { "type": "string" }
            },
            "required": ["name", "department"]
          }
        }
      ],
      "assertionsByInvocation": [
        {
          "prompt": "How much does Saskia earn?",
          "toolsWithExpectedCalls": {
            "getEmployeeRole": 1,
            "getEmployeeDepartment": 0
          },
          "expectedLastMessage": "Returning structured response: {'name': 'Saskia', 'role': 'Software Engineer'}",
          "expectedStructuredResponse": {
            "name": "Saskia",
            "role": "Software Engineer"
          },
          "llmRequestCount": 2
        }
      ]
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

Look for tests in `tests/` directories matching `test_responses.json` or `libs_langchain_v1_tests_unit_tests_agents_specifications_responses.json_test.py`
