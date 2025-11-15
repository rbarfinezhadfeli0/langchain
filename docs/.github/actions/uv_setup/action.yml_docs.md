# File Documentation: .github/actions/uv_setup/action.yml

## File Metadata

- **Path**: `.github/actions/uv_setup/action.yml`
- **Filename**: `action.yml`
- **Extension**: `.yml`
- **Size**: 1,109 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `.github/actions/uv_setup/action.yml`.

## Original Source

```yml
# Helper to set up Python and uv with caching

name: uv-install
description: Set up Python and uv with caching

inputs:
  python-version:
    description: Python version, supporting MAJOR.MINOR only
    required: true
  enable-cache:
    description: Enable caching for uv dependencies
    required: false
    default: "true"
  cache-suffix:
    description: Custom cache key suffix for cache invalidation
    required: false
    default: ""
  working-directory:
    description: Working directory for cache glob scoping
    required: false
    default: "**"

env:
  UV_VERSION: "0.5.25"

runs:
  using: composite
  steps:
    - name: Install uv and set the python version
      uses: astral-sh/setup-uv@v6
      with:
        version: ${{ env.UV_VERSION }}
        python-version: ${{ inputs.python-version }}
        enable-cache: ${{ inputs.enable-cache }}
        cache-dependency-glob: |
          ${{ inputs.working-directory }}/pyproject.toml
          ${{ inputs.working-directory }}/uv.lock
          ${{ inputs.working-directory }}/requirements*.txt
        cache-suffix: ${{ inputs.cache-suffix }}

```

## High-Level Overview

**File**: `.github/actions/uv_setup/action.yml`

This file contains 40 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.yml` format.

The file contains 40 lines of configuration data.

## Related Files

- **Source**: [.github/actions/uv_setup/action.yml](../../../.github/actions/uv_setup/action.yml)
- **Keyword Index**: [action.yml_kw.md](./action.yml_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

