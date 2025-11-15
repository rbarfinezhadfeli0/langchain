# Documentation: README.md

## File Metadata

- **Path**: `libs/model-profiles/langchain_model_profiles/data/augmentations/README.md`
- **Type**: .md
- **Size**: 1068 bytes
- **Lines**: 41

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

## Overview

This is a documentation file in MD format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_README.md` or `libs_model-profiles_langchain_model_profiles_data_augmentations_README.md_test.py`
