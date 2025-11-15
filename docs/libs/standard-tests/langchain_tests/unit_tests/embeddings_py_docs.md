# Documentation: libs/standard-tests/langchain_tests/unit_tests/embeddings.py

## File Metadata
- **Path**: `libs/standard-tests/langchain_tests/unit_tests/embeddings.py`
- **Type**: .py
- **Size**: 4597 bytes (4.49 KB)
- **Lines**: 135
- **Last Modified**: 1763196665.0

---

## Original Source

```py
"""Embeddings unit tests."""

import os
from abc import abstractmethod
from unittest import mock

import pytest
from langchain_core.embeddings import Embeddings
from pydantic import SecretStr

from langchain_tests.base import BaseStandardTests


class EmbeddingsTests(BaseStandardTests):
    """Embeddings tests base class."""

    @property
    @abstractmethod
    def embeddings_class(self) -> type[Embeddings]:
        """Embeddings class."""

    @property
    def embedding_model_params(self) -> dict:
        """Embeddings model parameters."""
        return {}

    @pytest.fixture
    def model(self) -> Embeddings:
        """Embeddings model fixture."""
        return self.embeddings_class(**self.embedding_model_params)


class EmbeddingsUnitTests(EmbeddingsTests):
    """Base class for embeddings unit tests.

    Test subclasses must implement the `embeddings_class` property to specify the
    embeddings model to be tested. You can also override the
    `embedding_model_params` property to specify initialization parameters.

    ```python
    from typing import Type

    from langchain_tests.unit_tests import EmbeddingsUnitTests
    from my_package.embeddings import MyEmbeddingsModel


    class TestMyEmbeddingsModelUnit(EmbeddingsUnitTests):
        @property
        def embeddings_class(self) -> Type[MyEmbeddingsModel]:
            # Return the embeddings model class to test here
            return MyEmbeddingsModel

        @property
        def embedding_model_params(self) -> dict:
            # Return initialization parameters for the model.
            return {"model": "model-001"}
    ```
    !!! note
        API references for individual test methods include troubleshooting tips.

    Testing initialization from environment variables
        Overriding the `init_from_env_params` property will enable additional tests
        for initialization from environment variables. See below for details.

        ??? note "`init_from_env_params`"

            This property is used in unit tests to test initialization from
            environment variables. It should return a tuple of three dictionaries
            that specify the environment variables, additional initialization args,
            and expected instance attributes to check.

            Defaults to empty dicts. If not overridden, the test is skipped.

            ```python
            @property
            def init_from_env_params(self) -> Tuple[dict, dict, dict]:
                return (
                    {
                        "MY_API_KEY": "api_key",
                    },
                    {
                        "model": "model-001",
                    },
                    {
                        "my_api_key": "api_key",
                    },
                )
            ```
    """

    def test_init(self) -> None:
        """Test model initialization.

        ??? note "Troubleshooting"

            If this test fails, ensure that `embedding_model_params` is specified
            and the model can be initialized from those params.
        """
        model = self.embeddings_class(**self.embedding_model_params)
        assert model is not None

    @property
    def init_from_env_params(self) -> tuple[dict, dict, dict]:
        """Init from env params.

        This property is used in unit tests to test initialization from environment
        variables. It should return a tuple of three dictionaries that specify the
        environment variables, additional initialization args, and expected instance
        attributes to check.
        """
        return {}, {}, {}

    def test_init_from_env(self) -> None:
        """Test initialization from environment variables.

        Relies on the `init_from_env_params` property.
        Test is skipped if that property is not set.

        ??? note "Troubleshooting"

            If this test fails, ensure that `init_from_env_params` is specified
            correctly and that model parameters are properly set from environment
            variables during initialization.
        """
        env_params, embeddings_params, expected_attrs = self.init_from_env_params
        if env_params:
            with mock.patch.dict(os.environ, env_params):
                model = self.embeddings_class(**embeddings_params)
            assert model is not None
            for k, expected in expected_attrs.items():
                actual = getattr(model, k)
                if isinstance(actual, SecretStr):
                    actual = actual.get_secret_value()
                assert actual == expected

```

---

## High-Level Overview

**Module Description:**
Embeddings unit tests.

**Summary:**
- **Imports**: 7 modules/functions imported
- **Classes**: 2 class definitions
- **Functions**: 6 function definitions

---

## Detailed Walkthrough

### Classes

#### `EmbeddingsTests` (line 14)

Embeddings tests base class.

**Methods**: `embeddings_class`, `embedding_model_params`, `model`

#### `EmbeddingsUnitTests` (line 33)

Base class for embeddings unit tests.

Test subclasses must implement the `embeddings_class` property to specify the
embeddings model to be tested. You can also override the
`embedding_model_params` property to specify initialization parameters.

```python
from typing import Type

from langchain_tests.unit_tests import EmbeddingsUnitTests
from my_package.embeddings import MyEmbeddingsModel


class TestMyEmbeddingsModelUnit(EmbeddingsUnitTests):
    @property
    def embeddings_class(self) -> Typ

**Methods**: `test_init`, `init_from_env_params`, `test_init_from_env`

### Functions

#### `embeddings_class(self)` (line 19)

Embeddings class.

#### `embedding_model_params(self)` (line 23)

Embeddings model parameters.

#### `model(self)` (line 28)

Embeddings model fixture.

#### `test_init(self)` (line 91)

Test model initialization.

??? note "Troubleshooting"

    If this test fails, ensure that `embedding_model_params` is specified
    and the model can be initialized from those params.

#### `init_from_env_params(self)` (line 103)

Init from env params.

This property is used in unit tests to test initialization from environment
variables. It should return a tuple of three dictionaries that specify the
environment variables, additional initialization args, and expected instance
attributes to check.

#### `test_init_from_env(self)` (line 113)

Test initialization from environment variables.

Relies on the `init_from_env_params` property.
Test is skipped if that property is not set.

??? note "Troubleshooting"

    If this test fails, ensure that `init_from_env_params` is specified
    correctly and that model parameters are properly set from environment
    variables during initialization.

### Dependencies

**Imported modules:**
- `abc.abstractmethod`
- `langchain_core.embeddings.Embeddings`
- `langchain_tests.base.BaseStandardTests`
- `os`
- `pydantic.SecretStr`
- `pytest`
- `unittest.mock`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/standard-tests/langchain_tests/unit_tests/embeddings_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
