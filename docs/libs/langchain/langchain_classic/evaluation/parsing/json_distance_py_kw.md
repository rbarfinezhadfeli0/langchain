# Keywords: libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/parsing/json_distance.py`.

---

### Classs

#### `JsonEditDistanceEvaluator`

- **Type**: class
- **Description**: An evaluator that calculates the edit distance between JSON strings.

This evaluator computes a normalized Damerau-Levenshtein distance between two JSON strings
after parsing them and converting them 
- **Line**: 11
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_distance.py:11](../libs/langchain/langchain_classic/evaluation/parsing/json_distance_docs.md)
- **Methods**: `__init__`, `requires_input`, `requires_reference`, `evaluation_name`, `_parse_json`, `_evaluate_strings`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the JsonEditDistanceEvaluator.

Args:
    string_distance: A callable that computes the distance between two strings.
        If not provided, a Damerau-Levenshtein distance from the `rapid
- **Line**: 34
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_distance.py:34](../libs/langchain/langchain_classic/evaluation/parsing/json_distance_docs.md)
- **Arguments**: `self`, `string_distance`, `canonicalize`

#### `_evaluate_strings`

- **Type**: function
- **Description**: Function: _evaluate_strings
- **Line**: 100
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_distance.py:100](../libs/langchain/langchain_classic/evaluation/parsing/json_distance_docs.md)
- **Arguments**: `self`, `prediction`, `reference`

#### `_parse_json`

- **Type**: function
- **Description**: Function: _parse_json
- **Line**: 94
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_distance.py:94](../libs/langchain/langchain_classic/evaluation/parsing/json_distance_docs.md)
- **Arguments**: `self`, `node`

#### `evaluation_name`

- **Type**: function
- **Description**: Function: evaluation_name
- **Line**: 91
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_distance.py:91](../libs/langchain/langchain_classic/evaluation/parsing/json_distance_docs.md)
- **Arguments**: `self`

#### `requires_input`

- **Type**: function
- **Description**: Function: requires_input
- **Line**: 81
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_distance.py:81](../libs/langchain/langchain_classic/evaluation/parsing/json_distance_docs.md)
- **Arguments**: `self`

#### `requires_reference`

- **Type**: function
- **Description**: Function: requires_reference
- **Line**: 86
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_distance.py:86](../libs/langchain/langchain_classic/evaluation/parsing/json_distance_docs.md)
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

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `Damerau`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `DamerauLevenshtein`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `Levenshtein`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `StringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `_canonicalize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `_string_distance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `alternative`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `behavior`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `between`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `calculates`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `canonical`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `canonicalization`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `canonicalize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `computation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `computes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `converting`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `converts`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `customized`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `distance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `dumps`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `edit`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `eliminate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `evaluate_strings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `evaluation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `evaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py

#### `extra`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_distance.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
