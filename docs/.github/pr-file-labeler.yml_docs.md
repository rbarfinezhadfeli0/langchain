# File Documentation: .github/pr-file-labeler.yml

## File Metadata

- **Path**: `.github/pr-file-labeler.yml`
- **Filename**: `pr-file-labeler.yml`
- **Extension**: `.yml`
- **Size**: 3,393 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `.github/pr-file-labeler.yml`.

## Original Source

```yml
# Label PRs (config)
# Automatically applies labels based on changed files and branch patterns

# Core packages
core:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/core/**/*"

langchain-classic:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/langchain/**/*"

langchain:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/langchain_v1/**/*"

cli:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/cli/**/*"

standard-tests:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/standard-tests/**/*"

model-profiles:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/model-profiles/**/*"

text-splitters:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/text-splitters/**/*"

# Partner integrations
integration:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/**/*"

anthropic:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/anthropic/**/*"

chroma:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/chroma/**/*"

deepseek:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/deepseek/**/*"

exa:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/exa/**/*"

fireworks:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/fireworks/**/*"

groq:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/groq/**/*"

huggingface:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/huggingface/**/*"

mistralai:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/mistralai/**/*"

nomic:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/nomic/**/*"

ollama:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/ollama/**/*"

openai:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/openai/**/*"

perplexity:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/perplexity/**/*"

prompty:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/prompty/**/*"

qdrant:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/qdrant/**/*"

xai:
  - changed-files:
      - any-glob-to-any-file:
          - "libs/partners/xai/**/*"

# Infrastructure and DevOps
infra:
  - changed-files:
      - any-glob-to-any-file:
          - ".github/**/*"
          - "Makefile"
          - ".pre-commit-config.yaml"
          - "scripts/**/*"
          - "docker/**/*"
          - "Dockerfile*"

github_actions:
  - changed-files:
      - any-glob-to-any-file:
          - ".github/workflows/**/*"
          - ".github/actions/**/*"

dependencies:
  - changed-files:
      - any-glob-to-any-file:
          - "**/pyproject.toml"
          - "uv.lock"
          - "**/requirements*.txt"
          - "**/poetry.lock"

# Documentation
documentation:
  - changed-files:
      - any-glob-to-any-file:
          - "**/*.md"
          - "**/*.rst"
          - "**/README*"

# Security related changes
security:
  - changed-files:
      - any-glob-to-any-file:
          - "**/*security*"
          - "**/*auth*"
          - "**/*credential*"
          - "**/*secret*"
          - "**/*token*"
          - ".github/workflows/security*"

```

## High-Level Overview

**File**: `.github/pr-file-labeler.yml`

This file contains 164 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.yml` format.

The file contains 164 lines of configuration data.

## Related Files

- **Source**: [.github/pr-file-labeler.yml](../.github/pr-file-labeler.yml)
- **Keyword Index**: [pr-file-labeler.yml_kw.md](./pr-file-labeler.yml_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

