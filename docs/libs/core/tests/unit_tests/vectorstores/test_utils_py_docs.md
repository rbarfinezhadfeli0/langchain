# Documentation: libs/core/tests/unit_tests/vectorstores/test_utils.py

## File Metadata
- **Path**: `libs/core/tests/unit_tests/vectorstores/test_utils.py`
- **Type**: .py
- **Size**: 6427 bytes (6.28 KB)
- **Lines**: 165
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Tests for langchain_core.vectorstores.utils module."""

import math

import pytest

pytest.importorskip("numpy")
import numpy as np

from langchain_core.vectorstores.utils import _cosine_similarity


class TestCosineSimilarity:
    """Tests for _cosine_similarity function."""

    def test_basic_cosine_similarity(self) -> None:
        """Test basic cosine similarity calculation."""
        # Simple orthogonal vectors
        x: list[list[float]] = [[1, 0], [0, 1]]
        y: list[list[float]] = [[1, 0], [0, 1]]
        result = _cosine_similarity(x, y)
        expected = np.array([[1.0, 0.0], [0.0, 1.0]])
        np.testing.assert_array_almost_equal(result, expected)

    def test_identical_vectors(self) -> None:
        """Test cosine similarity of identical vectors."""
        x: list[list[float]] = [[1, 2, 3]]
        y: list[list[float]] = [[1, 2, 3]]
        result = _cosine_similarity(x, y)
        expected = np.array([[1.0]])
        np.testing.assert_array_almost_equal(result, expected)

    def test_opposite_vectors(self) -> None:
        """Test cosine similarity of opposite vectors."""
        x: list[list[float]] = [[1, 2, 3]]
        y: list[list[float]] = [[-1, -2, -3]]
        result = _cosine_similarity(x, y)
        expected = np.array([[-1.0]])
        np.testing.assert_array_almost_equal(result, expected)

    def test_zero_vector(self) -> None:
        """Test cosine similarity with zero vector."""
        x: list[list[float]] = [[0, 0, 0]]
        y: list[list[float]] = [[1, 2, 3]]
        with pytest.raises(ValueError, match="NaN values found"):
            _cosine_similarity(x, y)

    def test_multiple_vectors(self) -> None:
        """Test cosine similarity with multiple vectors."""
        x: list[list[float]] = [[1, 0], [0, 1], [1, 1]]
        y: list[list[float]] = [[1, 0], [0, 1]]
        result = _cosine_similarity(x, y)
        expected = np.array(
            [
                [1.0, 0.0],
                [0.0, 1.0],
                [1 / math.sqrt(2), 1 / math.sqrt(2)],
            ]
        )
        np.testing.assert_array_almost_equal(result, expected)

    def test_numpy_array_input(self) -> None:
        """Test with numpy array inputs."""
        x: np.ndarray = np.array([[1, 0], [0, 1]])
        y: np.ndarray = np.array([[1, 0], [0, 1]])
        result = _cosine_similarity(x, y)
        expected = np.array([[1.0, 0.0], [0.0, 1.0]])
        np.testing.assert_array_almost_equal(result, expected)

    def test_mixed_input_types(self) -> None:
        """Test with mixed input types (list and numpy array)."""
        x: list[list[float]] = [[1, 0], [0, 1]]
        y: np.ndarray = np.array([[1, 0], [0, 1]])
        result = _cosine_similarity(x, y)
        expected = np.array([[1.0, 0.0], [0.0, 1.0]])
        np.testing.assert_array_almost_equal(result, expected)

    def test_higher_dimensions(self) -> None:
        """Test with higher dimensional vectors."""
        x: list[list[float]] = [[1, 0, 0, 0], [0, 1, 0, 0]]
        y: list[list[float]] = [[1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
        result = _cosine_similarity(x, y)
        expected = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, 0.0]])
        np.testing.assert_array_almost_equal(result, expected)

    def test_empty_matrices(self) -> None:
        """Test with empty matrices."""
        x: list[list[float]] = []
        y: list[list[float]] = []
        result = _cosine_similarity(x, y)
        expected = np.array([[]])
        np.testing.assert_array_equal(result, expected)

    def test_single_empty_matrix(self) -> None:
        """Test with one empty matrix."""
        x: list[list[float]] = []
        y: list[list[float]] = [[1, 2, 3]]
        result = _cosine_similarity(x, y)
        expected = np.array([[]])
        np.testing.assert_array_equal(result, expected)

    def test_dimension_mismatch_error(self) -> None:
        """Test error when matrices have different number of columns."""
        x: list[list[float]] = [[1, 2]]  # 2 columns
        y: list[list[float]] = [[1, 2, 3]]  # 3 columns

        with pytest.raises(
            ValueError, match="Number of columns in X and Y must be the same"
        ):
            _cosine_similarity(x, y)

    def test_nan_and_inf_handling(self) -> None:
        """Test that NaN and inf values are handled properly."""
        # Create vectors that would result in NaN/inf in similarity calculation
        x: list[list[float]] = [[0, 0]]  # Zero vector
        y: list[list[float]] = [[0, 0]]  # Zero vector
        with pytest.raises(ValueError, match="NaN values found"):
            _cosine_similarity(x, y)

    def test_large_values(self) -> None:
        """Test with large values to check numerical stability."""
        x: list[list[float]] = [[1e6, 1e6]]
        y: list[list[float]] = [[1e6, 1e6], [1e6, -1e6]]
        result = _cosine_similarity(x, y)
        expected = np.array([[1.0, 0.0]])
        np.testing.assert_array_almost_equal(result, expected)

    def test_small_values(self) -> None:
        """Test with very small values."""
        x: list[list[float]] = [[1e-10, 1e-10]]
        y: list[list[float]] = [[1e-10, 1e-10], [1e-10, -1e-10]]
        result = _cosine_similarity(x, y)
        expected = np.array([[1.0, 0.0]])
        np.testing.assert_array_almost_equal(result, expected)

    def test_single_vector_vs_multiple(self) -> None:
        """Test single vector against multiple vectors."""
        x: list[list[float]] = [[1, 1]]
        y: list[list[float]] = [[1, 0], [0, 1], [1, 1], [-1, -1]]
        result = _cosine_similarity(x, y)
        expected = np.array(
            [
                [
                    1 / math.sqrt(2),  # cos(45°)
                    1 / math.sqrt(2),  # cos(45°)
                    1.0,  # cos(0°)
                    -1.0,  # cos(180°)
                ]
            ]
        )
        np.testing.assert_array_almost_equal(result, expected)

    def test_single_dimension_vectors(self) -> None:
        """Test with single-dimension vectors."""
        x: list[list[float]] = [[5], [-3]]
        y: list[list[float]] = [[2], [-1], [4]]
        result = _cosine_similarity(x, y)
        expected = np.array(
            [
                [1.0, -1.0, 1.0],  # [5] vs [2], [-1], [4]
                [-1.0, 1.0, -1.0],  # [-3] vs [2], [-1], [4]
            ]
        )
        np.testing.assert_array_almost_equal(result, expected)

```

---

## High-Level Overview

**Module Description:**
Tests for langchain_core.vectorstores.utils module.

**Summary:**
- **Imports**: 4 modules/functions imported
- **Classes**: 1 class definitions
- **Functions**: 16 function definitions

---

## Detailed Walkthrough

### Classes

#### `TestCosineSimilarity` (line 13)

Tests for _cosine_similarity function.

**Methods**: `test_basic_cosine_similarity`, `test_identical_vectors`, `test_opposite_vectors`, `test_zero_vector`, `test_multiple_vectors`, `test_numpy_array_input`, `test_mixed_input_types`, `test_higher_dimensions`, `test_empty_matrices`, `test_single_empty_matrix`, `test_dimension_mismatch_error`, `test_nan_and_inf_handling`, `test_large_values`, `test_small_values`, `test_single_vector_vs_multiple`, `test_single_dimension_vectors`

### Functions

#### `test_basic_cosine_similarity(self)` (line 16)

Test basic cosine similarity calculation.

#### `test_identical_vectors(self)` (line 25)

Test cosine similarity of identical vectors.

#### `test_opposite_vectors(self)` (line 33)

Test cosine similarity of opposite vectors.

#### `test_zero_vector(self)` (line 41)

Test cosine similarity with zero vector.

#### `test_multiple_vectors(self)` (line 48)

Test cosine similarity with multiple vectors.

#### `test_numpy_array_input(self)` (line 62)

Test with numpy array inputs.

#### `test_mixed_input_types(self)` (line 70)

Test with mixed input types (list and numpy array).

#### `test_higher_dimensions(self)` (line 78)

Test with higher dimensional vectors.

#### `test_empty_matrices(self)` (line 86)

Test with empty matrices.

#### `test_single_empty_matrix(self)` (line 94)

Test with one empty matrix.

#### `test_dimension_mismatch_error(self)` (line 102)

Test error when matrices have different number of columns.

#### `test_nan_and_inf_handling(self)` (line 112)

Test that NaN and inf values are handled properly.

#### `test_large_values(self)` (line 120)

Test with large values to check numerical stability.

#### `test_small_values(self)` (line 128)

Test with very small values.

#### `test_single_vector_vs_multiple(self)` (line 136)

Test single vector against multiple vectors.

#### `test_single_dimension_vectors(self)` (line 153)

Test with single-dimension vectors.

### Dependencies

**Imported modules:**
- `langchain_core.vectorstores.utils._cosine_similarity`
- `math`
- `numpy`
- `pytest`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

This is a test file. Run using: `pytest libs/core/tests/unit_tests/vectorstores/test_utils.py`

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
