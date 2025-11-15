# Keywords: libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/embedding_distance/base.py`.

---

### Classs

#### `EmbeddingDistance`

- **Type**: class
- **Description**: Embedding Distance Metric.

Attributes:
    COSINE: Cosine distance metric.
    EUCLIDEAN: Euclidean distance metric.
    MANHATTAN: Manhattan distance metric.
    CHEBYSHEV: Chebyshev distance metric
- **Line**: 75
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:75](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Methods**: 

#### `EmbeddingDistanceEvalChain`

- **Type**: class
- **Description**: Embedding distance evaluation chain.

Use embedding distances to score semantic difference between
a prediction and reference.

Examples:
    >>> chain = EmbeddingDistanceEvalChain()
    >>> result = 
- **Line**: 346
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:346](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Methods**: `requires_reference`, `evaluation_name`, `input_keys`, `_call`, `_evaluate_strings`

#### `PairwiseEmbeddingDistanceEvalChain`

- **Type**: class
- **Description**: Use embedding distances to score semantic difference between two predictions.

Examples:
>>> chain = PairwiseEmbeddingDistanceEvalChain()
>>> result = chain.evaluate_string_pairs(prediction="Hello", p
- **Line**: 506
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:506](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Methods**: `input_keys`, `evaluation_name`, `_call`, `_evaluate_string_pairs`

#### `_EmbeddingDistanceChainMixin`

- **Type**: class
- **Description**: Shared functionality for embedding distance evaluators.

Attributes:
    embeddings: The embedding objects to vectorize the outputs.
    distance_metric: The distance metric to use for comparing the e
- **Line**: 93
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:93](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Methods**: `_validate_tiktoken_installed`, `output_keys`, `_prepare_output`, `_get_metric`, `_cosine_distance`, `_euclidean_distance`, `_manhattan_distance`, `_chebyshev_distance`, `_hamming_distance`, `_compute_score`

### Functions

#### `_call`

- **Type**: function
- **Description**: Compute the score for two predictions.

Args:
    inputs: The input data.
    run_manager: The callback manager.

Returns:
    The computed score.
- **Line**: 534
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:534](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chebyshev_distance`

- **Type**: function
- **Description**: Compute the Chebyshev distance between two vectors.

Args:
    a (np.ndarray): The first vector.
    b (np.ndarray): The second vector.

Returns:
    np.floating: The Chebyshev distance.
- **Line**: 286
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:286](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `a`, `b`

#### `_check_numpy`

- **Type**: function
- **Description**: Function: _check_numpy
- **Line**: 37
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:37](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: 

#### `_compute_score`

- **Type**: function
- **Description**: Compute the score based on the distance metric.

Args:
    vectors (np.ndarray): The input vectors.

Returns:
    The computed score.
- **Line**: 329
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:329](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `self`, `vectors`

#### `_cosine_distance`

- **Type**: function
- **Description**: Compute the cosine distance between two vectors.

Args:
    a (np.ndarray): The first vector.
    b (np.ndarray): The second vector.

Returns:
    np.ndarray: The cosine distance.
- **Line**: 193
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:193](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `a`, `b`

#### `_embedding_factory`

- **Type**: function
- **Description**: Create an `Embeddings` object.

Returns:
    The created `Embeddings` object.
- **Line**: 50
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:50](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: 

#### `_euclidean_distance`

- **Type**: function
- **Description**: Compute the Euclidean distance between two vectors.

Args:
    a (np.ndarray): The first vector.
    b (np.ndarray): The second vector.

Returns:
    np.floating: The Euclidean distance.
- **Line**: 241
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:241](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `a`, `b`

#### `_evaluate_string_pairs`

- **Type**: function
- **Description**: Evaluate the embedding distance between two predictions.

Args:
    prediction: The output string from the first model.
    prediction_b: The output string from the second model.
    callbacks: The ca
- **Line**: 588
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:588](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `self`

#### `_evaluate_strings`

- **Type**: function
- **Description**: Evaluate the embedding distance between a prediction and reference.

Args:
    prediction: The output string from the first model.
    reference: The output string from the second model.
    callbacks
- **Line**: 434
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:434](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `self`

#### `_get_metric`

- **Type**: function
- **Description**: Get the metric function for the given metric name.

Args:
    metric: The metric name.

Returns:
    The metric function.
- **Line**: 171
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:171](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `self`, `metric`

#### `_hamming_distance`

- **Type**: function
- **Description**: Compute the Hamming distance between two vectors.

Args:
    a (np.ndarray): The first vector.
    b (np.ndarray): The second vector.

Returns:
    np.floating: The Hamming distance.
- **Line**: 308
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:308](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `a`, `b`

#### `_import_numpy`

- **Type**: function
- **Description**: Function: _import_numpy
- **Line**: 24
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:24](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: 

#### `_manhattan_distance`

- **Type**: function
- **Description**: Compute the Manhattan distance between two vectors.

Args:
    a (np.ndarray): The first vector.
    b (np.ndarray): The second vector.

Returns:
    np.floating: The Manhattan distance.
- **Line**: 264
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:264](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `a`, `b`

#### `_prepare_output`

- **Type**: function
- **Description**: Function: _prepare_output
- **Line**: 165
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:165](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `self`, `result`

#### `_validate_tiktoken_installed`

- **Type**: function
- **Description**: Validate that the TikTok library is installed.

Args:
    values: The values to validate.

Returns:
    The validated values.
- **Line**: 105
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:105](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `cls`, `values`

#### `evaluation_name`

- **Type**: function
- **Description**: Return the evaluation name.
- **Line**: 529
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:529](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `self`

#### `input_keys`

- **Type**: function
- **Description**: Return the input keys of the chain.

Returns:
    The input keys.
- **Line**: 520
- **Reference**: [libs/langchain/langchain_classic/evaluation/embedding_distance/base.py:520](../libs/langchain/langchain_classic/evaluation/embedding_distance/base_docs.md)
- **Arguments**: `self`

### Imports

#### `enum.Enum`

- **Type**: import
- **Description**: Imported module or function: enum.Enum

#### `functools`

- **Type**: import
- **Description**: Imported module or function: functools

#### `importlib.util`

- **Type**: import
- **Description**: Imported module or function: importlib.util

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.evaluation.schema.PairwiseStringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.PairwiseStringEvaluator

#### `langchain_classic.evaluation.schema.StringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.StringEvaluator

#### `langchain_classic.schema.RUN_KEY`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.schema.RUN_KEY

#### `langchain_community.embeddings.openai.OpenAIEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_community.embeddings.openai.OpenAIEmbeddings

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.manager.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManagerForChainRun

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_core.utils.pre_init`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pre_init

#### `langchain_core.vectorstores.utils._cosine_similarity`

- **Type**: import
- **Description**: Imported module or function: langchain_core.vectorstores.utils._cosine_similarity

#### `langchain_openai.OpenAIEmbeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_openai.OpenAIEmbeddings

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `CHEBYSHEV`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `COSINE`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Chebyshev`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Compute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Cosine`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Distance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `EUCLIDEAN`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Embedding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Euclidean`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `F401`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Fallback`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Generally`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `HAMMING`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Hamming`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Hello`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `MANHATTAN`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Manhattan`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Metric`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `NumPy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `OpenAIEmbeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `PairwiseStringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Pure`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `Shared`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py

#### `StringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/embedding_distance/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
