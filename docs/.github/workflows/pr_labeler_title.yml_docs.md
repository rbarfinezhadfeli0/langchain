# File Documentation: .github/workflows/pr_labeler_title.yml

## File Metadata

- **Path**: `.github/workflows/pr_labeler_title.yml`
- **Filename**: `pr_labeler_title.yml`
- **Extension**: `.yml`
- **Size**: 1,248 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `.github/workflows/pr_labeler_title.yml`.

## Original Source

```yml
# Label PRs based on their titles.
#
# Uses conventional commit types from PR titles to apply labels.
# Note: Scope-based labeling (e.g., integration labels) is handled by pr_labeler_file.yml

name: "🏷️ PR Title Labeler"

on:
  # Safe since we're not checking out or running the PR's code
  # Never check out the PR's head in a pull_request_target job
  pull_request_target:
    types: [opened, edited]

jobs:
  pr-title-labeler:
    name: "label"
    permissions:
      contents: read
      pull-requests: write
      issues: write
    runs-on: ubuntu-latest

    steps:
      - name: Label PR based on title
        uses: bcoe/conventional-release-labels@v1
        with:
          token: ${{ secrets.GITHUB_TOKEN }}
          type_labels: >-
            {
              "feat": "feature",
              "fix": "fix",
              "docs": "documentation",
              "style": "linting",
              "refactor": "refactor",
              "perf": "performance",
              "test": "tests",
              "build": "infra",
              "ci": "infra",
              "chore": "infra",
              "revert": "revert",
              "release": "release",
              "breaking": "breaking"
            }
          ignored_types: '[]'

```

## High-Level Overview

**File**: `.github/workflows/pr_labeler_title.yml`

This file contains 45 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.yml` format.

The file contains 45 lines of configuration data.

## Related Files

- **Source**: [.github/workflows/pr_labeler_title.yml](../../.github/workflows/pr_labeler_title.yml)
- **Keyword Index**: [pr_labeler_title.yml_kw.md](./pr_labeler_title.yml_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

