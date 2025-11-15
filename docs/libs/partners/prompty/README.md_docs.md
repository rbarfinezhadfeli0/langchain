# File Documentation: libs/partners/prompty/README.md

## File Metadata

- **Path**: `libs/partners/prompty/README.md`
- **Filename**: `README.md`
- **Extension**: `.md`
- **Size**: 1,875 bytes
- **Last Modified**: 1763174973.0

## Purpose

This file is part of the LangChain repository at `libs/partners/prompty/README.md`.

## Original Source

```md
# langchain-prompty

[![PyPI - Version](https://img.shields.io/pypi/v/langchain-prompty?label=%20)](https://pypi.org/project/langchain-prompty/#history)
[![PyPI - License](https://img.shields.io/pypi/l/langchain-prompty)](https://opensource.org/licenses/MIT)
[![PyPI - Downloads](https://img.shields.io/pepy/dt/langchain-prompty)](https://pypistats.org/packages/langchain-prompty)
[![Twitter](https://img.shields.io/twitter/url/https/twitter.com/langchainai.svg?style=social&label=Follow%20%40LangChainAI)](https://twitter.com/langchainai)

Looking for the JS/TS version? Check out [LangChain.js](https://github.com/langchain-ai/langchainjs).

## Quick Install

```bash
pip install langchain-prompty
```

## 🤔 What is this?

This package contains the LangChain integration with Microsoft Prompty.

## 📖 Documentation

View the [documentation](https://docs.langchain.com/oss/python/integrations/providers/microsoft) for more details.

## Usage

Use the `create_chat_prompt` function to load `prompty` file as prompt.

```python
from langchain_prompty import create_chat_prompt

prompt = create_chat_prompt('<your .prompty file path>')
```

Then you can use the prompt for next steps.

Here is an example .prompty file:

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
  question: What is the meaning of life?
  chat_history: []
---
system:
You are an AI assistant who helps people find information.
As the assistant, you answer questions briefly, succinctly,
and in a personable manner using markdown and even add some personal flair with appropriate emojis.

{% for item in chat_history %}
{{item.role}}:
{{item.content}}
{% endfor %}


user:
{{input}}

```

```

## High-Level Overview

**File**: `libs/partners/prompty/README.md`

This file contains 70 lines of code/content.

### Text File Analysis

This text file contains 70 lines.

#### Markdown Structure

This markdown file contains the following sections:

- langchain-prompty
  - Quick Install
  - 🤔 What is this?
  - 📖 Documentation
  - Usage

This file contains approximately 250 words.

## Related Files

- **Source**: [libs/partners/prompty/README.md](../../../libs/partners/prompty/README.md)
- **Keyword Index**: [README.md_kw.md](./README.md_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

