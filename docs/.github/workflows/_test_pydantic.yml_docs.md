# File Documentation: .github/workflows/_test_pydantic.yml

## File Metadata

- **Path**: `.github/workflows/_test_pydantic.yml`
- **Filename**: `_test_pydantic.yml`
- **Extension**: `.yml`
- **Size**: 2,008 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `.github/workflows/_test_pydantic.yml`.

## Original Source

```yml
# Facilitate unit testing against different Pydantic versions for a provided package.

name: "🐍 Pydantic Version Testing"

on:
  workflow_call:
    inputs:
      working-directory:
        required: true
        type: string
        description: "From which folder this pipeline executes"
      python-version:
        required: false
        type: string
        description: "Python version to use"
        default: "3.12"
      pydantic-version:
        required: true
        type: string
        description: "Pydantic version to test."

permissions:
  contents: read

env:
  UV_FROZEN: "true"
  UV_NO_SYNC: "true"

jobs:
  build:
    defaults:
      run:
        working-directory: ${{ inputs.working-directory }}
    runs-on: ubuntu-latest
    timeout-minutes: 20
    name: "Pydantic ~=${{ inputs.pydantic-version }}"
    steps:
      - name: "📋 Checkout Code"
        uses: actions/checkout@v5

      - name: "🐍 Set up Python ${{ inputs.python-version }} + UV"
        uses: "./.github/actions/uv_setup"
        with:
          python-version: ${{ inputs.python-version }}
          cache-suffix: test-pydantic-${{ inputs.working-directory }}
          working-directory: ${{ inputs.working-directory }}

      - name: "📦 Install Test Dependencies"
        shell: bash
        run: uv sync --group test

      - name: "🔄 Install Specific Pydantic Version"
        shell: bash
        env:
          PYDANTIC_VERSION: ${{ inputs.pydantic-version }}
        run: VIRTUAL_ENV=.venv uv pip install "pydantic~=$PYDANTIC_VERSION"

      - name: "🧪 Run Core Tests"
        shell: bash
        run: |
          make test

      - name: "🧹 Verify Clean Working Directory"
        shell: bash
        run: |
          set -eu

          STATUS="$(git status)"
          echo "$STATUS"

          # grep will exit non-zero if the target message isn't found,
          # and `set -e` above will cause the step to fail.
          echo "$STATUS" | grep 'nothing to commit, working tree clean'

```

## High-Level Overview

**File**: `.github/workflows/_test_pydantic.yml`

This file contains 74 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.yml` format.

The file contains 74 lines of configuration data.

## Related Files

- **Source**: [.github/workflows/_test_pydantic.yml](../../.github/workflows/_test_pydantic.yml)
- **Keyword Index**: [_test_pydantic.yml_kw.md](./_test_pydantic.yml_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

