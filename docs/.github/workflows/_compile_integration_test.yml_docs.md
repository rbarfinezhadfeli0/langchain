# File Documentation: .github/workflows/_compile_integration_test.yml

## File Metadata

- **Path**: `.github/workflows/_compile_integration_test.yml`
- **Filename**: `_compile_integration_test.yml`
- **Extension**: `.yml`
- **Size**: 1,840 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `.github/workflows/_compile_integration_test.yml`.

## Original Source

```yml
# Validates that a package's integration tests compile without syntax or import errors.
#
# (If an integration test fails to compile, it won't run.)
#
# Called as part of check_diffs.yml workflow
#
# Runs pytest with compile marker to check syntax/imports.

name: "🔗 Compile Integration Tests"

on:
  workflow_call:
    inputs:
      working-directory:
        required: true
        type: string
        description: "From which folder this pipeline executes"
      python-version:
        required: true
        type: string
        description: "Python version to use"

permissions:
  contents: read

env:
  UV_FROZEN: "true"

jobs:
  build:
    defaults:
      run:
        working-directory: ${{ inputs.working-directory }}
    runs-on: ubuntu-latest
    timeout-minutes: 20
    name: "Python ${{ inputs.python-version }}"
    steps:
      - uses: actions/checkout@v5

      - name: "🐍 Set up Python ${{ inputs.python-version }} + UV"
        uses: "./.github/actions/uv_setup"
        with:
          python-version: ${{ inputs.python-version }}
          cache-suffix: compile-integration-tests-${{ inputs.working-directory }}
          working-directory: ${{ inputs.working-directory }}

      - name: "📦 Install Integration Dependencies"
        shell: bash
        run: uv sync --group test --group test_integration

      - name: "🔗 Check Integration Tests Compile"
        shell: bash
        run: uv run pytest -m compile tests/integration_tests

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

**File**: `.github/workflows/_compile_integration_test.yml`

This file contains 66 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.yml` format.

The file contains 66 lines of configuration data.

## Related Files

- **Source**: [.github/workflows/_compile_integration_test.yml](../../.github/workflows/_compile_integration_test.yml)
- **Keyword Index**: [_compile_integration_test.yml_kw.md](./_compile_integration_test.yml_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

