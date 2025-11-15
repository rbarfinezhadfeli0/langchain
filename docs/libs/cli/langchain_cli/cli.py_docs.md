# File Documentation: libs/cli/langchain_cli/cli.py

## File Metadata

- **Path**: `libs/cli/langchain_cli/cli.py`
- **Filename**: `cli.py`
- **Extension**: `.py`
- **Size**: 2,243 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/cli.py`.

## Original Source

```py
"""LangChain CLI."""

from __future__ import annotations

from typing import Annotated

import typer

from langchain_cli._version import __version__
from langchain_cli.namespaces import app as app_namespace
from langchain_cli.namespaces import integration as integration_namespace
from langchain_cli.namespaces import template as template_namespace
from langchain_cli.namespaces.migrate import main as migrate_namespace
from langchain_cli.utils.packages import get_langserve_export, get_package_root

app = typer.Typer(no_args_is_help=True, add_completion=False)
app.add_typer(
    template_namespace.package_cli,
    name="template",
    help=template_namespace.__doc__,
)
app.add_typer(app_namespace.app_cli, name="app", help=app_namespace.__doc__)
app.add_typer(
    integration_namespace.integration_cli,
    name="integration",
    help=integration_namespace.__doc__,
)

app.command(
    name="migrate",
    context_settings={
        # Let Grit handle the arguments
        "allow_extra_args": True,
        "ignore_unknown_options": True,
    },
)(
    migrate_namespace.migrate,
)


def _version_callback(*, show_version: bool) -> None:
    if show_version:
        typer.echo(f"langchain-cli {__version__}")
        raise typer.Exit


@app.callback()
def _main(
    *,
    version: bool = typer.Option(
        False,  # noqa: FBT003
        "--version",
        "-v",
        help="Print the current CLI version.",
        callback=_version_callback,
        is_eager=True,
    ),
) -> None:
    pass


@app.command()
def serve(
    *,
    port: Annotated[
        int | None,
        typer.Option(help="The port to run the server on"),
    ] = None,
    host: Annotated[
        str | None,
        typer.Option(help="The host to run the server on"),
    ] = None,
) -> None:
    """Start the LangServe app, whether it's a template or an app."""
    try:
        project_dir = get_package_root()
        pyproject = project_dir / "pyproject.toml"
        get_langserve_export(pyproject)
    except (KeyError, FileNotFoundError):
        # not a template
        app_namespace.serve(port=port, host=host)
    else:
        # is a template
        template_namespace.serve(port=port, host=host)


if __name__ == "__main__":
    app()

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/cli.py`

This file contains 89 lines of code/content.

### Python File Analysis

#### Imports

This file imports from the following modules:

- `__future__ import annotations`
- `typing import Annotated`
- `typer`
- `langchain_cli._version import __version__`
- `langchain_cli.namespaces import app as app_namespace`
- `langchain_cli.namespaces import integration as integration_namespace`
- `langchain_cli.namespaces import template as template_namespace`
- `langchain_cli.namespaces.migrate import main as migrate_namespace`
- `langchain_cli.utils.packages import get_langserve_export, get_package_root`

#### Functions

This file defines the following functions:

- `_version_callback(*, show_version: bool)`
- `_main(
    *,
    version: bool = typer.Option(
        False,  # noqa: FBT003
        "--version",
        "-v",
        help="Print the current CLI version.",
        callback=_version_callback,
        is_eager=True,
    )`
- `serve(
    *,
    port: Annotated[
        int | None,
        typer.Option(help="The port to run the server on")`

#### Documentation

This file contains 1 docstring(s) providing inline documentation.

## Related Files

- **Source**: [libs/cli/langchain_cli/cli.py](../../../libs/cli/langchain_cli/cli.py)
- **Keyword Index**: [cli.py_kw.md](./cli.py_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

