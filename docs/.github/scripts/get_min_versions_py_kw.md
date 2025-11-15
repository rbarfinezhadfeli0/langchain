# Keywords: .github/scripts/get_min_versions.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `.github/scripts/get_min_versions.py`.

---

### Functions

#### `_check_python_version_from_requirement`

- **Type**: function
- **Description**: Function: _check_python_version_from_requirement
- **Line**: 94
- **Reference**: [.github/scripts/get_min_versions.py:94](../.github/scripts/get_min_versions_docs.md)
- **Arguments**: `requirement`, `python_version`

#### `check_python_version`

- **Type**: function
- **Description**: Check if the given Python version matches the given constraints.

Args:
    version_string: A string representing the Python version (e.g. "3.8.5").
    constraint_string: A string representing the pa
- **Line**: 155
- **Reference**: [.github/scripts/get_min_versions.py:155](../.github/scripts/get_min_versions_docs.md)
- **Arguments**: `version_string`, `constraint_string`

#### `get_min_version_from_toml`

- **Type**: function
- **Description**: Function: get_min_version_from_toml
- **Line**: 111
- **Reference**: [.github/scripts/get_min_versions.py:111](../.github/scripts/get_min_versions_docs.md)
- **Arguments**: `toml_path`, `versions_for`, `python_version`

#### `get_minimum_version`

- **Type**: function
- **Description**: Find the minimum published version that satisfies the given constraints.

Args:
    package_name: Name of the package
    spec_string: Version specification string (e.g., ">=0.2.43,<0.4.0,!=0.3.0")

R
- **Line**: 56
- **Reference**: [.github/scripts/get_min_versions.py:56](../.github/scripts/get_min_versions_docs.md)
- **Arguments**: `package_name`, `spec_string`

#### `get_pypi_versions`

- **Type**: function
- **Description**: Fetch all available versions for a package from PyPI.

Args:
    package_name: Name of the package

Returns:
    List of all available versions

Raises:
    requests.exceptions.RequestException: If Py
- **Line**: 37
- **Reference**: [.github/scripts/get_min_versions.py:37](../.github/scripts/get_min_versions_docs.md)
- **Arguments**: `package_name`

### Imports

#### `collections.defaultdict`

- **Type**: import
- **Description**: Imported module or function: collections.defaultdict

#### `packaging.requirements.Requirement`

- **Type**: import
- **Description**: Imported module or function: packaging.requirements.Requirement

#### `packaging.specifiers.SpecifierSet`

- **Type**: import
- **Description**: Imported module or function: packaging.specifiers.SpecifierSet

#### `packaging.version.Version`

- **Type**: import
- **Description**: Imported module or function: packaging.version.Version

#### `packaging.version.parse`

- **Type**: import
- **Description**: Imported module or function: packaging.version.parse

#### `re`

- **Type**: import
- **Description**: Imported module or function: re

#### `requests`

- **Type**: import
- **Description**: Imported module or function: requests

#### `sys`

- **Type**: import
- **Description**: Imported module or function: sys

#### `tomli`

- **Type**: import
- **Description**: Imported module or function: tomli

#### `tomllib`

- **Type**: import
- **Description**: Imported module or function: tomllib

#### `typing.List`

- **Type**: import
- **Description**: Imported module or function: typing.List

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Call`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Error`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Fetch`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Iterate`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `KeyError`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Minimum`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Name`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Parse`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `PyPI`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `RequestException`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Requirement`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Rewrite`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `SQLAlchemy`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `SpecifierSet`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Store`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `TOML`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `Version`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `__main__`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `all_versions`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `anywhere`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `argument`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `argv`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `assert`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `available`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `because`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `below`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `break`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `changes`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `char`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `checked`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `command`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `compatible`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py

#### `constraint`

- **Type**: identifier
- **Description**: Identifier found in .github/scripts/get_min_versions.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
