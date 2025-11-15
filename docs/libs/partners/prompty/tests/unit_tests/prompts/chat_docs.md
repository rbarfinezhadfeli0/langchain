# Documentation: chat.prompty

## File Metadata

- **Path**: `libs/partners/prompty/tests/unit_tests/prompts/chat.prompty`
- **Type**: .prompty
- **Size**: 753 bytes
- **Lines**: 32

## Original Source

```prompty
---
name: Basic Prompt
description: A basic prompt that uses the GPT-3 chat API to answer questions
authors:
  - author_1
  - author_2
model:
  api: chat
  configuration:
    azure_deployment: gpt-35-turbo
sample:
  firstName: Jane
  lastName: Doe
  input: What is the meaning of life?
  chat_history: []
---
system:
You are an AI assistant who helps people find information.
As the assistant, you answer questions briefly, succinctly, 
and in a personable manner using markdown and even add some personal flair with appropriate emojis.

# Customer
You are helping {{firstName}} {{lastName}} to find answers to their questions.
Use their name to address them in your responses.

{{#chat_history}}
{{type}}:
{{content}}
{{/chat_history}}

user:
{{input}}
```

## Overview

File type: .prompty

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_chat.prompty` or `libs_partners_prompty_tests_unit_tests_prompts_chat.prompty_test.py`
