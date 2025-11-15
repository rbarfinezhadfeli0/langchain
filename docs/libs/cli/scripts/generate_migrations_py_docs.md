# Documentation: libs/cli/scripts/generate_migrations.py

## File Metadata
- **Path**: `libs/cli/scripts/generate_migrations.py`
- **Type**: .py
- **Size**: 3929 bytes (3.84 KB)
- **Lines**: 136
- **Last Modified**: 1763196664.0

---

## Original Source

```py
"""Script to generate migrations for the migration script."""

from __future__ import annotations

import json
import pkgutil
from pathlib import Path

import click

from langchain_cli.namespaces.migrate.generate.generic import (
    generate_simplified_migrations,
)
from langchain_cli.namespaces.migrate.generate.grit import (
    dump_migrations_as_grit,
)
from langchain_cli.namespaces.migrate.generate.partner import (
    get_migrations_for_partner_package,
)


@click.group()
def cli() -> None:
    """Migration scripts management."""


@cli.command()
@click.option(
    "--pkg1",
    default="langchain",
)
@click.option(
    "--pkg2",
    default="langchain_community",
)
@click.option(
    "--output",
    default=None,
    help="Output file for the migration script.",
)
@click.option(
    "--filter-by-all/--no-filter-by-all",
    default=True,
    help="Output file for the migration script.",
)
@click.option(
    "--format",
    "format_",
    type=click.Choice(["json", "grit"], case_sensitive=False),
    default="json",
    help="The output format for the migration script (json or grit).",
)
def generic(
    pkg1: str,
    pkg2: str,
    output: str | None,
    filter_by_all: bool,  # noqa: FBT001
    format_: str,
) -> None:
    """Generate a migration script."""
    click.echo("Migration script generated.")
    migrations = generate_simplified_migrations(pkg1, pkg2, filter_by_all=filter_by_all)

    if output is not None:
        name = output.removesuffix(".json").removesuffix(".grit")
    else:
        name = f"{pkg1}_to_{pkg2}"

    if output is None:
        output = f"{name}.json" if format_ == "json" else f"{name}.grit"

    if format_ == "json":
        dumped = json.dumps(migrations, indent=2, sort_keys=True)
    else:
        dumped = dump_migrations_as_grit(name, migrations)

    Path(output).write_text(dumped, encoding="utf-8")


def handle_partner(pkg: str, output: str | None = None) -> None:
    """Handle partner package migrations."""
    migrations = get_migrations_for_partner_package(pkg)
    # Run with python 3.9+
    name = pkg.removeprefix("langchain_")
    data = dump_migrations_as_grit(name, migrations)
    output_name = f"{name}.grit" if output is None else output
    if migrations:
        Path(output_name).write_text(data, encoding="utf-8")
        click.secho(f"LangChain migration script saved to {output_name}")
    else:
        click.secho(f"No migrations found for {pkg}", fg="yellow")


@cli.command()
@click.argument("pkg")
@click.option("--output", default=None, help="Output file for the migration script.")
def partner(pkg: str, output: str) -> None:
    """Generate migration scripts specifically for LangChain modules."""
    click.echo("Migration script for LangChain generated.")
    handle_partner(pkg, output)


@cli.command()
@click.argument("json_file")
def json_to_grit(json_file: str) -> None:
    """Generate a Grit migration from an old JSON migration file."""
    file = Path(json_file)
    with file.open() as f:
        migrations = json.load(f)
    name = file.stem
    data = dump_migrations_as_grit(name, migrations)
    output_name = f"{name}.grit"
    Path(output_name).write_text(data, encoding="utf-8")
    click.secho(f"GritQL migration script saved to {output_name}")


@cli.command()
def all_installed_partner_pkgs() -> None:
    """Generate migration scripts for all LangChain modules."""
    # Will generate migrations for all partner packages.
    # Define as "langchain_<partner_name>".
    # First let's determine which packages are installed in the environment
    # and then generate migrations for them.
    langchain_pkgs = [
        name
        for _, name, _ in pkgutil.iter_modules()
        if name.startswith("langchain_")
        and name not in {"langchain_core", "langchain_cli", "langchain_community"}
    ]
    for pkg in langchain_pkgs:
        handle_partner(pkg)


if __name__ == "__main__":
    cli()

```

---

## High-Level Overview

**Module Description:**
Script to generate migrations for the migration script.

**Summary:**
- **Imports**: 8 modules/functions imported
- **Classes**: 0 class definitions
- **Functions**: 6 function definitions

---

## Detailed Walkthrough

### Functions

#### `cli()` (line 23)

Migration scripts management.

#### `generic(pkg1, pkg2, output, filter_by_all, format_)` (line 53)

Generate a migration script.

#### `handle_partner(pkg, output)` (line 80)

Handle partner package migrations.

#### `partner(pkg, output)` (line 97)

Generate migration scripts specifically for LangChain modules.

#### `json_to_grit(json_file)` (line 105)

Generate a Grit migration from an old JSON migration file.

#### `all_installed_partner_pkgs()` (line 118)

Generate migration scripts for all LangChain modules.

### Dependencies

**Imported modules:**
- `__future__.annotations`
- `click`
- `json`
- `langchain_cli.namespaces.migrate.generate.generic.generate_simplified_migrations`
- `langchain_cli.namespaces.migrate.generate.grit.dump_migrations_as_grit`
- `langchain_cli.namespaces.migrate.generate.partner.get_migrations_for_partner_package`
- `pathlib.Path`
- `pkgutil`

---

## Usage & Examples

Import and use this module in your Python code.

---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

Look for tests in: `libs/cli/scripts/generate_migrations_test.py` or `tests/` directory

---

## Security & Performance Notes

---

*Generated by World's Best Repo Book Generator v1.0.0*
