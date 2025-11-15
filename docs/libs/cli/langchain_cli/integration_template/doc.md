# Documentation: libs/cli/langchain_cli/integration_template

## Role in the Project

The `libs/cli/langchain_cli/integration_template` directory is part of the LangChain repository structure.

## From README.md

# __package_name__

This package contains the LangChain integration with __ModuleName__

## Installation

```bash
pip install -U __package_name__
```

And you should configure credentials by setting the following environment variables:

* TODO: fill this out

## Chat Models

`Chat__ModuleName__` class exposes chat models from __ModuleName__.

```python
from __module_name__ import Chat__ModuleName__

model = Chat__ModuleName__()
model.invoke("Sing a ballad of LangChain.")
```

## Embeddings

`__ModuleName__Embeddings` class exposes embeddings from __ModuleName__.

```python
from __module_name__ import __ModuleName__Embeddings

embeddings = __ModuleName__Embeddings()
embeddings.embed_query("What is the meaning of life?")
```

## LLMs

`__ModuleName__LLM` class exposes LLMs from __ModuleName__.

```python
from __module_name__ import __ModuleName__LLM

model = __ModuleName__LLM()
model.invoke("The meaning of life is")
```


## Key Concepts

This folder contains components related to `integration_template`.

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

