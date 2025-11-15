# File Documentation: libs/model-profiles/langchain_model_profiles/data/augmentations/README.md

## File Metadata

- **Path**: `libs/model-profiles/langchain_model_profiles/data/augmentations/README.md`
- **Filename**: `README.md`
- **Extension**: `.md`
- **Size**: 1,130 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/model-profiles/langchain_model_profiles/data/augmentations/README.md`.

## Original Source

```md
# Profile augmentations

This directory contains LangChain-specific augmentations to the base model data from models.dev.

## Structure

```txt
augmentations/
├── providers/          # Provider-level augmentations (apply to all models from a provider)
│   ├── anthropic.toml
│   ├── openai.toml
│   └── ...
└── models/            # Model-specific augmentations (override provider defaults)
    ├── anthropic/
    │   └── claude-sonnet-4-5-20250929.toml
    └── openai/
        └── o1.toml
```

## Merge priority

Data is merged in the following order (later overrides earlier):

1. Base data from `models.json` (from models.dev API)
2. Provider-level augmentations from `augmentations/providers/{provider}.toml`
3. Model-level augmentations from `augmentations/models/{provider}/{model}.toml`

## TOML format

All augmentation files should use the following structure:

```toml
[profile]
# Add or override model profile fields
image_url_inputs = true
pdf_inputs = true
tool_choice = true
```

Available fields match the `ModelProfile` TypedDict in `model_profile.py`.

```

## High-Level Overview

**File**: `libs/model-profiles/langchain_model_profiles/data/augmentations/README.md`

This file contains 41 lines of code/content.

### Text File Analysis

This text file contains 41 lines.

#### Markdown Structure

This markdown file contains the following sections:

- Profile augmentations
  - Structure
  - Merge priority
  - TOML format
- Add or override model profile fields

This file contains approximately 125 words.

## Related Files

- **Source**: [libs/model-profiles/langchain_model_profiles/data/augmentations/README.md](../../../../../libs/model-profiles/langchain_model_profiles/data/augmentations/README.md)
- **Keyword Index**: [README.md_kw.md](./README.md_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

