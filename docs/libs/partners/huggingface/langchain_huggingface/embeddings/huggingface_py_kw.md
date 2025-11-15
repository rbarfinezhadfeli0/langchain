# Keywords: libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py`.

---

### Classs

#### `HuggingFaceEmbeddings`

- **Type**: class
- **Description**: HuggingFace sentence_transformers embedding models.

To use, you should have the `sentence_transformers` python package installed.

Example:
    ```python
    from langchain_huggingface import Hugging
- **Line**: 18
- **Reference**: [libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py:18](../libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_docs.md)
- **Methods**: `__init__`, `_embed`, `embed_documents`, `embed_query`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the sentence_transformer.
- **Line**: 64
- **Reference**: [libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py:64](../libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_docs.md)
- **Arguments**: `self`

#### `_embed`

- **Type**: function
- **Description**: Embed a text using the HuggingFace transformer model.

Args:
    texts: The list of texts to embed.
    encode_kwargs: Keyword arguments to pass when calling the
        `encode` method for the docume
- **Line**: 107
- **Reference**: [libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py:107](../libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_docs.md)
- **Arguments**: `self`, `texts`, `encode_kwargs`

#### `embed_documents`

- **Type**: function
- **Description**: Compute doc embeddings using a HuggingFace transformer model.

Args:
    texts: The list of texts to embed.

Returns:
    List of embeddings, one for each text.
- **Line**: 145
- **Reference**: [libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py:145](../libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_docs.md)
- **Arguments**: `self`, `texts`

#### `embed_query`

- **Type**: function
- **Description**: Compute query embeddings using a HuggingFace transformer model.

Args:
    text: The text to embed.

Returns:
    Embeddings for the text.
- **Line**: 157
- **Reference**: [libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py:157](../libs/partners/huggingface/langchain_huggingface/embeddings/huggingface_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_core.embeddings.Embeddings`

- **Type**: import
- **Description**: Imported module or function: langchain_core.embeddings.Embeddings

#### `langchain_huggingface.utils.import_utils.IMPORT_ERROR`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.utils.import_utils.IMPORT_ERROR

#### `langchain_huggingface.utils.import_utils.is_ipex_available`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.utils.import_utils.is_ipex_available

#### `langchain_huggingface.utils.import_utils.is_optimum_intel_available`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.utils.import_utils.is_optimum_intel_available

#### `langchain_huggingface.utils.import_utils.is_optimum_intel_version`

- **Type**: import
- **Description**: Imported module or function: langchain_huggingface.utils.import_utils.is_optimum_intel_version

#### `optimum.intel.IPEXSentenceTransformer`

- **Type**: import
- **Description**: Imported module or function: optimum.intel.IPEXSentenceTransformer

#### `pydantic.BaseModel`

- **Type**: import
- **Description**: Imported module or function: pydantic.BaseModel

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `sentence_transformers`

- **Type**: import
- **Description**: Imported module or function: sentence_transformers

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Backend`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Compute`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Embed`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Embeddings`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Expected`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `GPUs`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `HuggingFace`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `IPEXSentenceTransformer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Model`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Sentence`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `SentenceTransformer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Tensor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Transformer`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `TypeError`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `_client`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `alias`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `also`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `array`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `backend`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `batch_size`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `cache_folder`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `calling`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `default_factory`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `default_prompt_name`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `device`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py

#### `dict`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/huggingface/langchain_huggingface/embeddings/huggingface.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
