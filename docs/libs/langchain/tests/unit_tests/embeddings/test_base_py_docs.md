# Documentation: libs/langchain/tests/unit_tests/embeddings/test_base.py

## File Metadata
- **Path**: `libs/langchain/tests/unit_tests/embeddings/test_base.py`
- **Type**: .py
- **Size**: 3621 bytes (3.54 KB)
- **Lines**: 112
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Test embeddings base module."""

import pytest

from langchain_classic.embeddings.base import (
    _SUPPORTED_PROVIDERS,
    _infer_model_and_provider,
    _parse_model_string,
)


def test_parse_model_string() -> None:
    """Test parsing model strings into provider and model components."""
    assert _parse_model_string("openai:text-embedding-3-small") == (
        "openai",
        "text-embedding-3-small",
    )
    assert _parse_model_string("bedrock:amazon.titan-embed-text-v1") == (
        "bedrock",
        "amazon.titan-embed-text-v1",
    )
    assert _parse_model_string("huggingface:BAAI/bge-base-en:v1.5") == (
        "huggingface",
        "BAAI/bge-base-en:v1.5",
    )


def test_parse_model_string_errors() -> None:
    """Test error cases for model string parsing."""
    with pytest.raises(ValueError, match="Model name must be"):
        _parse_model_string("just-a-model-name")

    with pytest.raises(ValueError, match="Invalid model format "):
        _parse_model_string("")

    with pytest.raises(ValueError, match="is not supported"):
        _parse_model_string(":model-name")

    with pytest.raises(ValueError, match="Model name cannot be empty"):
        _parse_model_string("openai:")

    with pytest.raises(
        ValueError,
        match="Provider 'invalid-provider' is not supported",
    ):
        _parse_model_string("invalid-provider:model-name")

    for provider in _SUPPORTED_PROVIDERS:
        with pytest.raises(ValueError, match=f"{provider}"):
            _parse_model_string("invalid-provider:model-name")


def test_infer_model_and_provider() -> None:
    """Test model and provider inference from different input formats."""
    assert _infer_model_and_provider("openai:text-embedding-3-small") == (
        "openai",
        "text-embedding-3-small",
    )

    assert _infer_model_and_provider(
        model="text-embedding-3-small",
        provider="openai",
    ) == ("openai", "text-embedding-3-small")

    assert _infer_model_and_provider(
        model="ft:text-embedding-3-small",
        provider="openai",
    ) == ("openai", "ft:text-embedding-3-small")

    assert _infer_model_and_provider(model="openai:ft:text-embedding-3-small") == (
        "openai",
        "ft:text-embedding-3-small",
    )


def test_infer_model_and_provider_errors() -> None:
    """Test error cases for model and provider inference."""
    # Test missing provider
    with pytest.raises(ValueError, match="Must specify either"):
        _infer_model_and_provider("text-embedding-3-small")

    # Test empty model
    with pytest.raises(ValueError, match="Model name cannot be empty"):
        _infer_model_and_provider("")

    # Test empty provider with model
    with pytest.raises(ValueError, match="Must specify either"):
        _infer_model_and_provider("model", provider="")

    # Test invalid provider
    with pytest.raises(ValueError, match="Provider 'invalid' is not supported") as exc:
        _infer_model_and_provider("model", provider="invalid")
    # Test provider list is in error
    for provider in _SUPPORTED_PROVIDERS:
        assert provider in str(exc.value)


@pytest.mark.parametrize(
    "provider",
    sorted(_SUPPORTED_PROVIDERS.keys()),
)
def test_supported_providers_package_names(provider: str) -> None:
    """Test that all supported providers have valid package names."""
    package = _SUPPORTED_PROVIDERS[provider]
    assert "-" not in package
    assert package.startswith("langchain_")
    assert package.islower()


def test_is_sorted() -> None:
    assert list(_SUPPORTED_PROVIDERS) == sorted(_SUPPORTED_PROVIDERS.keys())

```

---

## High-Level Overview

**Module Description:**
Test embeddings base module.

**Summary:**
- **Imports**: 4 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 6 function definitions

---

## Detailed Walkthrough

### Functions

#### `test_parse_model_string()` (line 12)

Test parsing model strings into provider and model components.

#### `test_parse_model_string_errors()` (line 28)

Test error cases for model string parsing.

#### `test_infer_model_and_provider()` (line 53)

Test model and provider inference from different input formats.

#### `test_infer_model_and_provider_errors()` (line 76)

Test error cases for model and provider inference.

#### `test_supported_providers_package_names(provider)` (line 102)

Test that all supported providers have valid package names.

#### `test_is_sorted()` (line 110)

### Dependencies

**Imported modules:**
- `langchain_classic.embeddings.base._SUPPORTED_PROVIDERS`
- `langchain_classic.embeddings.base._infer_model_and_provider`
- `langchain_classic.embeddings.base._parse_model_string`
- `pytest`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/langchain/tests/unit_tests/embeddings/test_base.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
