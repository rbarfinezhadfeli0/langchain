# Documentation: libs/cli/langchain_cli/package_template

## Role in the Project

The `libs/cli/langchain_cli/package_template` directory is part of the LangChain repository structure.

## From README.md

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


## Key Concepts

This folder contains components related to `package_template`.

## Directory Structure

See [index.md](./index.md) for a complete listing of files and subfolders.

## How to Work with This Folder

1. Review the [index.md](./index.md) to understand the folder structure
2. Check individual file documentation (`*_docs.md`) for detailed information
3. Use the [sub.md](./sub.md) keyword index to find specific concepts

## Cross References

- **Parent Documentation**: [../doc.md](../doc.md)
- **Folder Index**: [index.md](./index.md)
- **Keyword Index**: [sub.md](./sub.md)

