# Keywords: libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py`.

---

### Functions

#### `embedding_distance_eval_chain`

- **Type**: function
- **Description**: Create a EmbeddingDistanceEvalChain.
- **Line**: 52
- **Reference**: [libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py:52](../libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding_docs.md)
- **Arguments**: 

#### `pairwise_embedding_distance_eval_chain`

- **Type**: function
- **Description**: Create a PairwiseEmbeddingDistanceEvalChain.
- **Line**: 46
- **Reference**: [libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py:46](../libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding_docs.md)
- **Arguments**: 

#### `test_embedding_distance_eval_chain`

- **Type**: function
- **Description**: Function: test_embedding_distance_eval_chain
- **Line**: 140
- **Reference**: [libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py:140](../libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding_docs.md)
- **Arguments**: `embedding_distance_eval_chain`

#### `test_pairwise_embedding_distance_eval_chain_chebyshev_distance`

- **Type**: function
- **Description**: Test the chebyshev distance.
- **Line**: 100
- **Reference**: [libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py:100](../libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding_docs.md)
- **Arguments**: `pairwise_embedding_distance_eval_chain`, `vectors`

#### `test_pairwise_embedding_distance_eval_chain_cosine_similarity`

- **Type**: function
- **Description**: Test the cosine similarity.
- **Line**: 58
- **Reference**: [libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py:58](../libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding_docs.md)
- **Arguments**: `pairwise_embedding_distance_eval_chain`, `vectors`

#### `test_pairwise_embedding_distance_eval_chain_embedding_distance`

- **Type**: function
- **Description**: Test the embedding distance.
- **Line**: 128
- **Reference**: [libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py:128](../libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding_docs.md)
- **Arguments**: `pairwise_embedding_distance_eval_chain`

#### `test_pairwise_embedding_distance_eval_chain_euclidean_distance`

- **Type**: function
- **Description**: Test the euclidean distance.
- **Line**: 72
- **Reference**: [libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py:72](../libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding_docs.md)
- **Arguments**: `pairwise_embedding_distance_eval_chain`, `vectors`

#### `test_pairwise_embedding_distance_eval_chain_hamming_distance`

- **Type**: function
- **Description**: Test the hamming distance.
- **Line**: 114
- **Reference**: [libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py:114](../libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding_docs.md)
- **Arguments**: `pairwise_embedding_distance_eval_chain`, `vectors`

#### `test_pairwise_embedding_distance_eval_chain_manhattan_distance`

- **Type**: function
- **Description**: Test the manhattan distance.
- **Line**: 86
- **Reference**: [libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py:86](../libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding_docs.md)
- **Arguments**: `pairwise_embedding_distance_eval_chain`, `vectors`

#### `vectors`

- **Type**: function
- **Description**: Create two random vectors.
- **Line**: 12
- **Reference**: [libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py:12](../libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding_docs.md)
- **Arguments**: 

### Imports

#### `langchain_classic.evaluation.embedding_distance.EmbeddingDistance`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.embedding_distance.EmbeddingDistance

#### `langchain_classic.evaluation.embedding_distance.EmbeddingDistanceEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.embedding_distance.EmbeddingDistanceEvalChain

#### `langchain_classic.evaluation.embedding_distance.PairwiseEmbeddingDistanceEvalChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.embedding_distance.PairwiseEmbeddingDistanceEvalChain

#### `numpy`

- **Type**: import
- **Description**: Imported module or function: numpy

#### `pytest`

- **Type**: import
- **Description**: Imported module or function: pytest

#### `scipy.spatial.distance.chebyshev`

- **Type**: import
- **Description**: Imported module or function: scipy.spatial.distance.chebyshev

#### `scipy.spatial.distance.cityblock`

- **Type**: import
- **Description**: Imported module or function: scipy.spatial.distance.cityblock

#### `scipy.spatial.distance.euclidean`

- **Type**: import
- **Description**: Imported module or function: scipy.spatial.distance.euclidean

#### `scipy.spatial.distance.hamming`

- **Type**: import
- **Description**: Imported module or function: scipy.spatial.distance.hamming

### Identifiers

#### `CHEBYSHEV`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `COSINE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `EUCLIDEAN`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `EmbeddingDistance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `EmbeddingDistanceEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `HAMMING`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `MANHATTAN`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `PairwiseEmbeddingDistanceEvalChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `Test`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `_compute_score`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `chebyshev`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `cityblock`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `cosine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `distance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `distance_metric`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `embedding_distance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `euclidean`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `evaluate_string_pairs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `evaluate_strings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `evaluation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `expected`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `fixture`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `hamming`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `isclose`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `linalg`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `manhattan`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `mark`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `ndarray`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `norm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `openai`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `prediction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `prediction_b`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `random`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `reference`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `requires`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `scipy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `score`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `similarity`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py

#### `single`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/tests/integration_tests/evaluation/embedding_distance/test_embedding.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
