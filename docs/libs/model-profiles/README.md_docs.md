# File Documentation: libs/model-profiles/README.md

## File Metadata

- **Path**: `libs/model-profiles/README.md`
- **Filename**: `README.md`
- **Extension**: `.md`
- **Size**: 2,510 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/model-profiles/README.md`.

## Original Source

```md
# 🦜🪪 langchain-model-profiles

[![PyPI - Version](https://img.shields.io/pypi/v/langchain-model-profiles?label=%20)](https://pypi.org/project/langchain-model-profiles/#history)
[![PyPI - License](https://img.shields.io/pypi/l/langchain-model-profiles)](https://opensource.org/licenses/MIT)
[![PyPI - Downloads](https://img.shields.io/pepy/dt/langchain-model-profiles)](https://pypistats.org/packages/langchain-model-profiles)
[![Twitter](https://img.shields.io/twitter/url/https/twitter.com/langchainai.svg?style=social&label=Follow%20%40LangChainAI)](https://twitter.com/langchainai)

> [!WARNING]
> This package is currently in development and the API is subject to change.

Centralized reference of LLM capabilities for LangChain chat models.

## Quick Install

```bash
pip install "langchain[model-profiles]"
```

## 🤔 What is this?

`langchain-model-profiles` enables programmatic access to model capabilities through a `.profile` property on LangChain chat models.

This allows you to query model-specific features such as context window sizes, supported input/output modalities, structured output support, tool calling capabilities, and more.

## 📖 Documentation

For full documentation, see the [API reference](https://reference.langchain.com/python/langchain_model_profiles/). For conceptual guides, tutorials, and examples on using LangChain, see the [LangChain Docs](https://docs.langchain.com/oss/python/langchain/overview).

---

## Data sources

This package is built on top of the excellent work by the [models.dev](https://github.com/sst/models.dev) project, an open source initiative that provides model capability data.

This package augments the data from models.dev with some additional fields. We intend to keep this aligned with the upstream project as it evolves.

## Usage

Access model capabilities through the `.profile` property on any LangChain chat model:

```python
# pip install "langchain[openai]"

from langchain.chat_models import init_chat_model

model = init_chat_model("openai:gpt-5")
profile = model.profile

# Check specific capabilities
if profile.get("structured_output"):
    print(f"This model supports a dedicated structured output feature.")

if profile.get("max_input_tokens"):
    print(f"Max input tokens: {profile.get('max_input_tokens')}")

if profile.get("..."):
    ...
```

## Available fields

See `ModelProfile` in [`model_profile.py`](./langchain_model_profiles/model_profile.py) for the full list of available fields and their descriptions.

```

## High-Level Overview

**File**: `libs/model-profiles/README.md`

This file contains 63 lines of code/content.

### Text File Analysis

This text file contains 63 lines.

#### Markdown Structure

This markdown file contains the following sections:

- 🦜🪪 langchain-model-profiles
  - Quick Install
  - 🤔 What is this?
  - 📖 Documentation
  - Data sources
  - Usage
- pip install "langchain[openai]"
- Check specific capabilities
  - Available fields

This file contains approximately 331 words.

## Related Files

- **Source**: [libs/model-profiles/README.md](../../libs/model-profiles/README.md)
- **Keyword Index**: [README.md_kw.md](./README.md_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

