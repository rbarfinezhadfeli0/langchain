# Keywords: libs/langchain/langchain_classic/evaluation/parsing/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/parsing/base.py`.

---

### Classs

#### `JsonEqualityEvaluator`

- **Type**: class
- **Description**: Json Equality Evaluator.

Evaluate whether the prediction is equal to the reference after
parsing both as JSON.

This evaluator checks if the prediction, after parsing as JSON, is equal
    to the ref
- **Line**: 91
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/base.py:91](../libs/langchain/langchain_classic/evaluation/parsing/base_docs.md)
- **Methods**: `__init__`, `requires_input`, `requires_reference`, `evaluation_name`, `_parse_json`, `_evaluate_strings`

#### `JsonValidityEvaluator`

- **Type**: class
- **Description**: Evaluate whether the prediction is valid JSON.

This evaluator checks if the prediction is a valid JSON string. It does not
    require any input or reference.

Attributes:
    requires_input: Whether
- **Line**: 17
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/base.py:17](../libs/langchain/langchain_classic/evaluation/parsing/base_docs.md)
- **Methods**: `__init__`, `requires_input`, `requires_reference`, `evaluation_name`, `_evaluate_strings`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the JsonEqualityEvaluator.

Args:
    operator: A custom operator to compare the parsed JSON objects.
        Defaults to equality (`eq`).
- **Line**: 124
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/base.py:124](../libs/langchain/langchain_classic/evaluation/parsing/base_docs.md)
- **Arguments**: `self`, `operator`

#### `_evaluate_strings`

- **Type**: function
- **Description**: Evaluate the prediction string.

Args:
    prediction: The prediction string to evaluate.
    reference: The reference string to compare against.
    **kwargs: Additional keyword arguments (not used).
- **Line**: 158
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/base.py:158](../libs/langchain/langchain_classic/evaluation/parsing/base_docs.md)
- **Arguments**: `self`, `prediction`, `reference`

#### `_parse_json`

- **Type**: function
- **Description**: Function: _parse_json
- **Line**: 149
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/base.py:149](../libs/langchain/langchain_classic/evaluation/parsing/base_docs.md)
- **Arguments**: `self`, `string`

#### `evaluation_name`

- **Type**: function
- **Description**: Function: evaluation_name
- **Line**: 146
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/base.py:146](../libs/langchain/langchain_classic/evaluation/parsing/base_docs.md)
- **Arguments**: `self`

#### `requires_input`

- **Type**: function
- **Description**: Function: requires_input
- **Line**: 136
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/base.py:136](../libs/langchain/langchain_classic/evaluation/parsing/base_docs.md)
- **Arguments**: `self`

#### `requires_reference`

- **Type**: function
- **Description**: Function: requires_reference
- **Line**: 141
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/base.py:141](../libs/langchain/langchain_classic/evaluation/parsing/base_docs.md)
- **Arguments**: `self`

### Imports

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_classic.evaluation.schema.StringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.StringEvaluator

#### `langchain_core.utils.json.parse_json_markdown`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.json.parse_json_markdown

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

#### `operator.eq`

- **Type**: import
- **Description**: Imported module or function: operator.eq

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Always`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Equality`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Evaluate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Evaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Evaluators`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Expecting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `JSONDecodeError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `John`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Json`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Passing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `StringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `York`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `_logger`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `against`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `checks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `city`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `compare`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `contains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `custom`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `does`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `double`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `enclosed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py

#### `equal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
