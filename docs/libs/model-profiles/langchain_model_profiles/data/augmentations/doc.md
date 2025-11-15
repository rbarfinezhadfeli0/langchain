# Documentation: libs/model-profiles/langchain_model_profiles/data/augmentations

## Role in the Project

The `libs/model-profiles/langchain_model_profiles/data/augmentations` directory is part of the LangChain repository structure.

## From README.md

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


## Key Concepts

This folder contains components related to `augmentations`.

## Directory Structure

See [index.md](./index.md) for a complete listing of files and subfolders.

## How to Work with This Folder

1. Review the [index.md](./index.md) to understand the folder structure
2. Check individual file documentation (`*_docs.md`) for detailed information
3. Use the [sub.md](./sub.md) keyword index to find specific concepts

## Cross References

- **Parent Documentation**: [../doc.md](../doc.md)
- **Folder Index**: [index.md](./index.md)
- **Keyword Index**: [sub.md](./sub.md)

