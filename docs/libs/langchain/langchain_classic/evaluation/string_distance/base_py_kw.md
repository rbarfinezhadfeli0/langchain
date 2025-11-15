# Keywords: libs/langchain/langchain_classic/evaluation/string_distance/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/string_distance/base.py`.

---

### Classs

#### `PairwiseStringDistanceEvalChain`

- **Type**: class
- **Description**: Compute string edit distances between two predictions.
- **Line**: 325
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:325](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Methods**: `input_keys`, `evaluation_name`, `_call`, `_evaluate_string_pairs`

#### `StringDistance`

- **Type**: class
- **Description**: Distance metric to use.

Attributes:
    `DAMERAU_LEVENSHTEIN`: The Damerau-Levenshtein distance.
    `LEVENSHTEIN`: The Levenshtein distance.
    `JARO`: The Jaro distance.
    `JARO_WINKLER`: The Ja
- **Line**: 41
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:41](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Methods**: 

#### `StringDistanceEvalChain`

- **Type**: class
- **Description**: Compute string distances between the prediction and the reference.

Examples:
----------
>>> from langchain_classic.evaluation import StringDistanceEvalChain
>>> evaluator = StringDistanceEvalChain()

- **Line**: 165
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:165](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Methods**: `requires_input`, `requires_reference`, `input_keys`, `evaluation_name`, `_call`, `_evaluate_strings`

#### `_RapidFuzzChainMixin`

- **Type**: class
- **Description**: Shared methods for the rapidfuzz string distance evaluators.
- **Line**: 61
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:61](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Methods**: `validate_dependencies`, `output_keys`, `_prepare_output`, `_get_metric`, `metric`, `compute_metric`

### Functions

#### `_call`

- **Type**: function
- **Description**: Compute the string distance between two predictions.

Args:
    inputs: The input values.
    run_manager: The callback manager.

Returns:
    The evaluation results containing the score.
- **Line**: 347
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:347](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_evaluate_string_pairs`

- **Type**: function
- **Description**: Evaluate the string distance between two predictions.

Args:
    prediction: The first prediction string.
    prediction_b: The second prediction string.
    callbacks: The callbacks to use.
    tags:
- **Line**: 385
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:385](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `self`

#### `_evaluate_strings`

- **Type**: function
- **Description**: Evaluate the string distance between the prediction and the reference.

Args:
    prediction: The prediction string.
    reference: The reference string.
    input: The input string.
    callbacks: Th
- **Line**: 250
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:250](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `self`

#### `_get_metric`

- **Type**: function
- **Description**: Get the distance metric function based on the distance type.

Args:
    distance: The distance type.
    normalize_score: Whether to normalize the score.

Returns:
    The distance metric function.

R
- **Line**: 106
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:106](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `distance`

#### `_load_rapidfuzz`

- **Type**: function
- **Description**: Load the RapidFuzz library.

Raises:
    ImportError: If the rapidfuzz library is not installed.

Returns:
    The `rapidfuzz.distance` module.
- **Line**: 21
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:21](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: 

#### `_prepare_output`

- **Type**: function
- **Description**: Prepare the output dictionary.

Args:
    result: The evaluation results.

Returns:
    The prepared output dictionary.
- **Line**: 91
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:91](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `self`, `result`

#### `compute_metric`

- **Type**: function
- **Description**: Compute the distance between two strings.

Args:
    a: The first string.
    b: The second string.

Returns:
    The distance between the two strings.
- **Line**: 152
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:152](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `self`, `a`, `b`

#### `evaluation_name`

- **Type**: function
- **Description**: Get the evaluation name.

Returns:
    The evaluation name.
- **Line**: 338
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:338](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `self`

#### `input_keys`

- **Type**: function
- **Description**: Get the input keys.

Returns:
    The input keys.
- **Line**: 329
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:329](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `self`

#### `metric`

- **Type**: function
- **Description**: Get the distance metric function.

Returns:
    The distance metric function.
- **Line**: 141
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:141](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Get the output keys.

Returns:
    The output keys.
- **Line**: 83
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:83](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `self`

#### `requires_input`

- **Type**: function
- **Description**: This evaluator does not require input.
- **Line**: 188
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:188](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `self`

#### `requires_reference`

- **Type**: function
- **Description**: This evaluator does not require a reference.
- **Line**: 193
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:193](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `self`

#### `validate_dependencies`

- **Type**: function
- **Description**: Validate that the rapidfuzz library is installed.

Args:
    values: The input values.

Returns:
    The validated values.
- **Line**: 70
- **Reference**: [libs/langchain/langchain_classic/evaluation/string_distance/base.py:70](../libs/langchain/langchain_classic/evaluation/string_distance/base_docs.md)
- **Arguments**: `cls`, `values`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `enum.Enum`

- **Type**: import
- **Description**: Imported module or function: enum.Enum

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

#### `langchain_core.callbacks.Callbacks`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.Callbacks

#### `langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.AsyncCallbackManagerForChainRun

#### `langchain_core.callbacks.manager.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.manager.CallbackManagerForChainRun

#### `langchain_core.utils.pre_init`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.pre_init

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `rapidfuzz`

- **Type**: import
- **Description**: Imported module or function: rapidfuzz

#### `rapidfuzz.distance`

- **Type**: import
- **Description**: Imported module or function: rapidfuzz.distance

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Applies`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `AsyncCallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Asynchronously`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Compute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Damerau`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `DamerauLevenshtein`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Distance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `FuzzyMatchStringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `HAMMING`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Hamming`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `INDEL`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Indel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `JARO`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Jaro`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `JaroWinkler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `LEVENSHTEIN`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Levenshtein`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Mindy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `PairwiseStringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Prepare`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `RapidFuzz`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Shared`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `String`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `StringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Using`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py

#### `Winkler`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/string_distance/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
