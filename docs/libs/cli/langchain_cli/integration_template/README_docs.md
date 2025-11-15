# Documentation: README.md

## File Metadata

- **Path**: `libs/cli/langchain_cli/integration_template/README.md`
- **Type**: .md
- **Size**: 932 bytes
- **Lines**: 47

## Original Source

```md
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

```

## Overview

This is a documentation file in MD format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_README.md` or `libs_cli_langchain_cli_integration_template_README.md_test.py`
