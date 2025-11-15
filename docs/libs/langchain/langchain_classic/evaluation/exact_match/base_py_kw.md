# Keywords: libs/langchain/langchain_classic/evaluation/exact_match/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/exact_match/base.py`.

---

### Classs

#### `ExactMatchStringEvaluator`

- **Type**: class
- **Description**: Compute an exact match between the prediction and the reference.

Examples:
----------
>>> evaluator = ExactMatchChain()
>>> evaluator.evaluate_strings(
        prediction="Mindy is the CTO",
        
- **Line**: 9
- **Reference**: [libs/langchain/langchain_classic/evaluation/exact_match/base.py:9](../libs/langchain/langchain_classic/evaluation/exact_match/base_docs.md)
- **Methods**: `__init__`, `requires_input`, `requires_reference`, `input_keys`, `evaluation_name`, `_evaluate_strings`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the `ExactMatchStringEvaluator`.

Args:
    ignore_case: Whether to ignore case when comparing strings.
    ignore_punctuation: Whether to ignore punctuation when comparing strings.
    ign
- **Line**: 26
- **Reference**: [libs/langchain/langchain_classic/evaluation/exact_match/base.py:26](../libs/langchain/langchain_classic/evaluation/exact_match/base_docs.md)
- **Arguments**: `self`

#### `_evaluate_strings`

- **Type**: function
- **Description**: Evaluate the exact match between the prediction and the reference.

Args:
    prediction: The prediction string.
    reference: The reference string.
    **kwargs: Additional keyword arguments (not us
- **Line**: 75
- **Reference**: [libs/langchain/langchain_classic/evaluation/exact_match/base.py:75](../libs/langchain/langchain_classic/evaluation/exact_match/base_docs.md)
- **Arguments**: `self`

#### `evaluation_name`

- **Type**: function
- **Description**: Get the evaluation name.

Returns:
    The evaluation name.
- **Line**: 66
- **Reference**: [libs/langchain/langchain_classic/evaluation/exact_match/base.py:66](../libs/langchain/langchain_classic/evaluation/exact_match/base_docs.md)
- **Arguments**: `self`

#### `input_keys`

- **Type**: function
- **Description**: Get the input keys.

Returns:
    The input keys.
- **Line**: 57
- **Reference**: [libs/langchain/langchain_classic/evaluation/exact_match/base.py:57](../libs/langchain/langchain_classic/evaluation/exact_match/base_docs.md)
- **Arguments**: `self`

#### `requires_input`

- **Type**: function
- **Description**: This evaluator does not require input.
- **Line**: 47
- **Reference**: [libs/langchain/langchain_classic/evaluation/exact_match/base.py:47](../libs/langchain/langchain_classic/evaluation/exact_match/base_docs.md)
- **Arguments**: `self`

#### `requires_reference`

- **Type**: function
- **Description**: This evaluator requires a reference.
- **Line**: 52
- **Reference**: [libs/langchain/langchain_classic/evaluation/exact_match/base.py:52](../libs/langchain/langchain_classic/evaluation/exact_match/base_docs.md)
- **Arguments**: `self`

### Imports

#### `langchain_classic.evaluation.schema.StringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.StringEvaluator

#### `string`

- **Type**: import
- **Description**: Imported module or function: string

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `Compute`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `Evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `ExactMatchChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `Mindy`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `StringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `case`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `comparing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `digits`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `evaluate_strings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `evaluation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `evaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `exact`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `exact_match`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `ignore_case`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `ignore_numbers`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `ignore_punctuation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `list`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `lower`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `maketrans`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `match`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `name`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `numbers`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `override`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `prediction`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `property`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py

#### `punctuation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/exact_match/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
