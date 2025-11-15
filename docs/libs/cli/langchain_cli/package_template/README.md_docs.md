# File Documentation: libs/cli/langchain_cli/package_template/README.md

## File Metadata

- **Path**: `libs/cli/langchain_cli/package_template/README.md`
- **Filename**: `README.md`
- **Extension**: `.md`
- **Size**: 1,644 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/cli/langchain_cli/package_template/README.md`.

## Original Source

```md
# __package_name__

TODO: What does this package do

## Environment Setup

TODO: What environment variables need to be set (if any)

## Usage

To use this package, you should first have the LangChain CLI installed:

```shell
pip install -U langchain-cli
```

To create a new LangChain project and install this as the only package, you can do:

```shell
langchain app new my-app --package __package_name__
```

If you want to add this to an existing project, you can just run:

```shell
langchain app add __package_name__
```

And add the following code to your `server.py` file:

```python
__app_route_code__
```

(Optional) Let's now configure LangSmith.
LangSmith will help us trace, monitor and debug LangChain applications.
You can sign up for LangSmith [here](https://smith.langchain.com/).
If you don't have access, you can skip this section

```shell
export LANGSMITH_TRACING=true
export LANGSMITH_API_KEY=<your-api-key>
export LANGSMITH_PROJECT=<your-project>  # if not specified, defaults to "default"
```

If you are inside this directory, then you can spin up a LangServe instance directly by:

```shell
langchain serve
```

This will start the FastAPI app with a server is running locally at
[http://localhost:8000](http://localhost:8000)

We can see all templates at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
We can access the playground at [http://127.0.0.1:8000/__package_name__/playground](http://127.0.0.1:8000/__package_name__/playground)

We can access the template from code with:

```python
from langserve.client import RemoteRunnable

runnable = RemoteRunnable("http://localhost:8000/__package_name__")
```

```

## High-Level Overview

**File**: `libs/cli/langchain_cli/package_template/README.md`

This file contains 65 lines of code/content.

### Text File Analysis

This text file contains 65 lines.

#### Markdown Structure

This markdown file contains the following sections:

- __package_name__
  - Environment Setup
  - Usage

This file contains approximately 250 words.

## Related Files

- **Source**: [libs/cli/langchain_cli/package_template/README.md](../../../../libs/cli/langchain_cli/package_template/README.md)
- **Keyword Index**: [README.md_kw.md](./README.md_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

