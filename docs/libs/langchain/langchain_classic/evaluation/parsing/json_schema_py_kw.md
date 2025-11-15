# Keywords: libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/evaluation/parsing/json_schema.py`.

---

### Classs

#### `JsonSchemaEvaluator`

- **Type**: class
- **Description**: An evaluator that validates a JSON prediction against a JSON schema reference.

This evaluator checks if a given JSON prediction conforms to the provided JSON schema.
If the prediction is valid, the s
- **Line**: 9
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_schema.py:9](../libs/langchain/langchain_classic/evaluation/parsing/json_schema_docs.md)
- **Methods**: `__init__`, `requires_input`, `requires_reference`, `evaluation_name`, `_parse_json`, `_validate`, `_evaluate_strings`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initializes the JsonSchemaEvaluator.

Raises:
    ImportError: If the jsonschema package is not installed.
- **Line**: 36
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_schema.py:36](../libs/langchain/langchain_classic/evaluation/parsing/json_schema_docs.md)
- **Arguments**: `self`

#### `_evaluate_strings`

- **Type**: function
- **Description**: Function: _evaluate_strings
- **Line**: 88
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_schema.py:88](../libs/langchain/langchain_classic/evaluation/parsing/json_schema_docs.md)
- **Arguments**: `self`, `prediction`, `input`, `reference`

#### `_parse_json`

- **Type**: function
- **Description**: Function: _parse_json
- **Line**: 67
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_schema.py:67](../libs/langchain/langchain_classic/evaluation/parsing/json_schema_docs.md)
- **Arguments**: `self`, `node`

#### `_validate`

- **Type**: function
- **Description**: Function: _validate
- **Line**: 78
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_schema.py:78](../libs/langchain/langchain_classic/evaluation/parsing/json_schema_docs.md)
- **Arguments**: `self`, `prediction`, `schema`

#### `evaluation_name`

- **Type**: function
- **Description**: Returns the name of the evaluation.
- **Line**: 63
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_schema.py:63](../libs/langchain/langchain_classic/evaluation/parsing/json_schema_docs.md)
- **Arguments**: `self`

#### `requires_input`

- **Type**: function
- **Description**: Returns whether the evaluator requires input.
- **Line**: 53
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_schema.py:53](../libs/langchain/langchain_classic/evaluation/parsing/json_schema_docs.md)
- **Arguments**: `self`

#### `requires_reference`

- **Type**: function
- **Description**: Returns whether the evaluator requires reference.
- **Line**: 58
- **Reference**: [libs/langchain/langchain_classic/evaluation/parsing/json_schema.py:58](../libs/langchain/langchain_classic/evaluation/parsing/json_schema_docs.md)
- **Arguments**: `self`

### Imports

#### `jsonschema`

- **Type**: import
- **Description**: Imported module or function: jsonschema

#### `jsonschema.ValidationError`

- **Type**: import
- **Description**: Imported module or function: jsonschema.ValidationError

#### `jsonschema.validate`

- **Type**: import
- **Description**: Imported module or function: jsonschema.validate

#### `langchain_classic.evaluation.schema.StringEvaluator`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.evaluation.schema.StringEvaluator

#### `langchain_core.utils.json.parse_json_markdown`

- **Type**: import
- **Description**: Imported module or function: langchain_core.utils.json.parse_json_markdown

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `Examples`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `F401`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `Initializes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `John`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `StringEvaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `ValidationError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `against`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `checks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `conforms`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `error`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `errors`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `evaluate_strings`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `evaluation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `evaluator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `float`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `hasattr`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `install`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `installed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `instance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `integer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `isinstance`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `json`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `json_schema_validation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `kwargs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `langchain_classic`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py

#### `langchain_core`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/evaluation/parsing/json_schema.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
