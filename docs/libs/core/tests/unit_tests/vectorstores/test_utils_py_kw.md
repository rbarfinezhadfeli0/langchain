# Keywords: libs/core/tests/unit_tests/vectorstores/test_utils.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/tests/unit_tests/vectorstores/test_utils.py`.

---

### Classs

#### `TestCosineSimilarity`

- **Type**: class
- **Description**: Tests for _cosine_similarity function.
- **Line**: 13
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:13](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Methods**: `test_basic_cosine_similarity`, `test_identical_vectors`, `test_opposite_vectors`, `test_zero_vector`, `test_multiple_vectors`, `test_numpy_array_input`, `test_mixed_input_types`, `test_higher_dimensions`, `test_empty_matrices`, `test_single_empty_matrix`

### Functions

#### `test_basic_cosine_similarity`

- **Type**: function
- **Description**: Test basic cosine similarity calculation.
- **Line**: 16
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:16](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_dimension_mismatch_error`

- **Type**: function
- **Description**: Test error when matrices have different number of columns.
- **Line**: 102
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:102](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_empty_matrices`

- **Type**: function
- **Description**: Test with empty matrices.
- **Line**: 86
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:86](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_higher_dimensions`

- **Type**: function
- **Description**: Test with higher dimensional vectors.
- **Line**: 78
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:78](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_identical_vectors`

- **Type**: function
- **Description**: Test cosine similarity of identical vectors.
- **Line**: 25
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:25](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_large_values`

- **Type**: function
- **Description**: Test with large values to check numerical stability.
- **Line**: 120
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:120](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_mixed_input_types`

- **Type**: function
- **Description**: Test with mixed input types (list and numpy array).
- **Line**: 70
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:70](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_multiple_vectors`

- **Type**: function
- **Description**: Test cosine similarity with multiple vectors.
- **Line**: 48
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:48](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_nan_and_inf_handling`

- **Type**: function
- **Description**: Test that NaN and inf values are handled properly.
- **Line**: 112
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:112](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_numpy_array_input`

- **Type**: function
- **Description**: Test with numpy array inputs.
- **Line**: 62
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:62](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_opposite_vectors`

- **Type**: function
- **Description**: Test cosine similarity of opposite vectors.
- **Line**: 33
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:33](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_single_dimension_vectors`

- **Type**: function
- **Description**: Test with single-dimension vectors.
- **Line**: 153
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:153](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_single_empty_matrix`

- **Type**: function
- **Description**: Test with one empty matrix.
- **Line**: 94
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:94](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_single_vector_vs_multiple`

- **Type**: function
- **Description**: Test single vector against multiple vectors.
- **Line**: 136
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:136](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_small_values`

- **Type**: function
- **Description**: Test with very small values.
- **Line**: 128
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:128](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

#### `test_zero_vector`

- **Type**: function
- **Description**: Test cosine similarity with zero vector.
- **Line**: 41
- **Reference**: [libs/core/tests/unit_tests/vectorstores/test_utils.py:41](../libs/core/tests/unit_tests/vectorstores/test_utils_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_core.vectorstores.utils._cosine_similarity`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.utils._cosine_similarity

#### `math`

- **Type**: import
- **Description**: Imported module or function: math

#### `numpy`

- **Type**: import
- **Description**: Imported module or function: numpy

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

### Identifiers

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `Simple`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `Tests`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `Zero`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `_cosine_similarity`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `against`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `assert_array_almost_equal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `assert_array_equal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `basic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `calculation`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `columns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `cosine`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `different`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `dimension`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `dimensional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `empty`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `function`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `handled`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `have`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `higher`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `identical`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `importorskip`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `large`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `match`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `matrices`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `matrix`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `mixed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `module`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `multiple`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `must`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `ndarray`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `number`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py

#### `numerical`

- **Type**: identifier
- **Description**: Identifier found in libs/core/tests/unit_tests/vectorstores/test_utils.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
