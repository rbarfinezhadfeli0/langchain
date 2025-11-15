# Keywords: libs/model-profiles/langchain_model_profiles/_data_loader.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/model-profiles/langchain_model_profiles/_data_loader.py`.

---

### Classs

#### `_DataLoader`

- **Type**: class
- **Description**: Loads and merges model profile data from base and augmentations.

See the README in `data/augmentations` directory for more details on the
augmentation structure and merge priority.
- **Line**: 15
- **Reference**: [libs/model-profiles/langchain_model_profiles/_data_loader.py:15](../libs/model-profiles/langchain_model_profiles/_data_loader_docs.md)
- **Methods**: `__init__`, `_base_data_path`, `_augmentations_dir`, `_merged_data`, `_load_provider_augmentations`, `_load_model_augmentations`, `get_profile_data`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the loader.
- **Line**: 22
- **Reference**: [libs/model-profiles/langchain_model_profiles/_data_loader.py:22](../libs/model-profiles/langchain_model_profiles/_data_loader_docs.md)
- **Arguments**: `self`

#### `_augmentations_dir`

- **Type**: function
- **Description**: Get path to augmentations directory.
- **Line**: 35
- **Reference**: [libs/model-profiles/langchain_model_profiles/_data_loader.py:35](../libs/model-profiles/langchain_model_profiles/_data_loader_docs.md)
- **Arguments**: `self`

#### `_base_data_path`

- **Type**: function
- **Description**: Get path to base data file.

`models.json` is the downloaded data from models.dev.
- **Line**: 27
- **Reference**: [libs/model-profiles/langchain_model_profiles/_data_loader.py:27](../libs/model-profiles/langchain_model_profiles/_data_loader_docs.md)
- **Arguments**: `self`

#### `_load_model_augmentations`

- **Type**: function
- **Description**: Load all model-level augmentations.

Returns:
    Nested `dict`: `provider_id` -> `model_id` -> augmentation data.
- **Line**: 96
- **Reference**: [libs/model-profiles/langchain_model_profiles/_data_loader.py:96](../libs/model-profiles/langchain_model_profiles/_data_loader_docs.md)
- **Arguments**: `self`

#### `_load_provider_augmentations`

- **Type**: function
- **Description**: Load all provider-level augmentations.

Returns:
    `dict` mapping provider IDs to their augmentation data.
- **Line**: 75
- **Reference**: [libs/model-profiles/langchain_model_profiles/_data_loader.py:75](../libs/model-profiles/langchain_model_profiles/_data_loader_docs.md)
- **Arguments**: `self`

#### `_merged_data`

- **Type**: function
- **Description**: Load and merge all data once at startup.

Merging order:

1. Base data from `models.json`
2. Provider-level augmentations from `augmentations/providers/{provider}.toml`
3. Model-level augmentations fr
- **Line**: 40
- **Reference**: [libs/model-profiles/langchain_model_profiles/_data_loader.py:40](../libs/model-profiles/langchain_model_profiles/_data_loader_docs.md)
- **Arguments**: `self`

#### `get_profile_data`

- **Type**: function
- **Description**: Get merged profile data for a specific model.

Args:
    provider_id: The provider identifier.
    model_id: The model identifier.

Returns:
    Merged model data `dict` or `None` if not found.
- **Line**: 124
- **Reference**: [libs/model-profiles/langchain_model_profiles/_data_loader.py:124](../libs/model-profiles/langchain_model_profiles/_data_loader_docs.md)
- **Arguments**: `self`, `provider_id`, `model_id`

### Imports

#### `functools.cached_property`

- **Type**: import
- **Description**: Imported module or function: functools.cached_property

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `sys`

- **Type**: import
- **Description**: Imported module or function: sys

#### `tomli`

- **Type**: import
- **Description**: Imported module or function: tomli

#### `tomllib`

- **Type**: import
- **Description**: Imported module or function: tomllib

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Apply`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Data`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Fully`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Loads`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Merge`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Merged`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Merging`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Nested`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Provider`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `README`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `__file__`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `_data_dir`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `applied`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `augmentation`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `augmentations`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `cached_property`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `contents`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `continue`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `details`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `directory`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `downloaded`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `exceptions`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `exists`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `file`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `functools`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `glob`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `highest`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `identifier`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `import`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `is_dir`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `items`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `iterdir`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `level`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `load`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py

#### `loader`

- **Type**: identifier
- **Description**: Identifier found in libs/model-profiles/langchain_model_profiles/_data_loader.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
