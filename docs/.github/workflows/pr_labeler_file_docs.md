# Documentation: pr_labeler_file.yml

## File Metadata

- **Path**: `.github/workflows/pr_labeler_file.yml`
- **Type**: .yml
- **Size**: 730 bytes
- **Lines**: 29

## Original Source

```yml
# Label PRs based on changed files.
#
# See `.github/pr-file-labeler.yml` to see rules for each label/directory.

name: "🏷️ Pull Request Labeler"

on:
  # Safe since we're not checking out or running the PR's code
  # Never check out the PR's head in a pull_request_target job
  pull_request_target:
    types: [opened, synchronize, reopened, edited]

jobs:
  labeler:
    name: "label"
    permissions:
      contents: read
      pull-requests: write
      issues: write
    runs-on: ubuntu-latest

    steps:
      - name: Label Pull Request
        uses: actions/labeler@v6
        with:
          repo-token: "${{ secrets.GITHUB_TOKEN }}"
          configuration-path: .github/pr-file-labeler.yml
          sync-labels: false

```

## Overview

This is a configuration file in YML format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_pr_labeler_file.yml` or `.github_workflows_pr_labeler_file.yml_test.py`
