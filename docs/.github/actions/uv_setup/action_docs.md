# Documentation: action.yml

## File Metadata

- **Path**: `.github/actions/uv_setup/action.yml`
- **Type**: .yml
- **Size**: 1109 bytes
- **Lines**: 40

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

## Overview

This is a configuration file in YML format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_action.yml` or `.github_actions_uv_setup_action.yml_test.py`
