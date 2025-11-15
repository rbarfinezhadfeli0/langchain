# Keywords: libs/cli/scripts/generate_migrations.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/cli/scripts/generate_migrations.py`.

---

### Functions

#### `all_installed_partner_pkgs`

- **Type**: function
- **Description**: Generate migration scripts for all LangChain modules.
- **Line**: 118
- **Reference**: [libs/cli/scripts/generate_migrations.py:118](../libs/cli/scripts/generate_migrations_docs.md)
- **Arguments**: 

#### `cli`

- **Type**: function
- **Description**: Migration scripts management.
- **Line**: 23
- **Reference**: [libs/cli/scripts/generate_migrations.py:23](../libs/cli/scripts/generate_migrations_docs.md)
- **Arguments**: 

#### `generic`

- **Type**: function
- **Description**: Generate a migration script.
- **Line**: 53
- **Reference**: [libs/cli/scripts/generate_migrations.py:53](../libs/cli/scripts/generate_migrations_docs.md)
- **Arguments**: `pkg1`, `pkg2`, `output`, `filter_by_all`, `format_`

#### `handle_partner`

- **Type**: function
- **Description**: Handle partner package migrations.
- **Line**: 80
- **Reference**: [libs/cli/scripts/generate_migrations.py:80](../libs/cli/scripts/generate_migrations_docs.md)
- **Arguments**: `pkg`, `output`

#### `json_to_grit`

- **Type**: function
- **Description**: Generate a Grit migration from an old JSON migration file.
- **Line**: 105
- **Reference**: [libs/cli/scripts/generate_migrations.py:105](../libs/cli/scripts/generate_migrations_docs.md)
- **Arguments**: `json_file`

#### `partner`

- **Type**: function
- **Description**: Generate migration scripts specifically for LangChain modules.
- **Line**: 97
- **Reference**: [libs/cli/scripts/generate_migrations.py:97](../libs/cli/scripts/generate_migrations_docs.md)
- **Arguments**: `pkg`, `output`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `click`

- **Type**: import
- **Description**: Imported module or function: click

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_cli.namespaces.migrate.generate.generic.generate_simplified_migrations`

- **Type**: import
- **Description**: Imported module or function: langchain_cli.namespaces.migrate.generate.generic.generate_simplified_migrations

#### `langchain_cli.namespaces.migrate.generate.grit.dump_migrations_as_grit`

- **Type**: import
- **Description**: Imported module or function: langchain_cli.namespaces.migrate.generate.grit.dump_migrations_as_grit

#### `langchain_cli.namespaces.migrate.generate.partner.get_migrations_for_partner_package`

- **Type**: import
- **Description**: Imported module or function: langchain_cli.namespaces.migrate.generate.partner.get_migrations_for_partner_package

#### `pathlib.Path`

- **Type**: import
- **Description**: Imported module or function: pathlib.Path

#### `pkgutil`

- **Type**: import
- **Description**: Imported module or function: pkgutil

### Identifiers

#### `Choice`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `Define`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `First`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `Generate`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `Grit`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `GritQL`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `LangChain`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `Migration`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `Script`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `Will`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `__main__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `_to_`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `argument`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `case_sensitive`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `command`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `determine`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `dump_migrations_as_grit`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `dumped`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `dumps`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `echo`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `encoding`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `environment`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `file`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `filter`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `filter_by_all`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `format`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `format_`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `generate`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `generate_simplified_migrations`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `generated`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `get_migrations_for_partner_package`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `grit`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py

#### `group`

- **Type**: identifier
- **Description**: Identifier found in libs/cli/scripts/generate_migrations.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
