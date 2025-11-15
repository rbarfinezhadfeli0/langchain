# Keywords: libs/text-splitters/langchain_text_splitters/sentence_transformers.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/text-splitters/langchain_text_splitters/sentence_transformers.py`.

---

### Classs

#### `SentenceTransformersTokenTextSplitter`

- **Type**: class
- **Description**: Splitting text to tokens using sentence model tokenizer.
- **Line**: 20
- **Reference**: [libs/text-splitters/langchain_text_splitters/sentence_transformers.py:20](../libs/text-splitters/langchain_text_splitters/sentence_transformers_docs.md)
- **Methods**: `__init__`, `_initialize_chunk_configuration`, `split_text`, `count_tokens`, `_encode`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Create a new TextSplitter.
- **Line**: 23
- **Reference**: [libs/text-splitters/langchain_text_splitters/sentence_transformers.py:23](../libs/text-splitters/langchain_text_splitters/sentence_transformers_docs.md)
- **Arguments**: `self`, `chunk_overlap`, `model_name`, `tokens_per_chunk`

#### `_encode`

- **Type**: function
- **Description**: Function: _encode
- **Line**: 106
- **Reference**: [libs/text-splitters/langchain_text_splitters/sentence_transformers.py:106](../libs/text-splitters/langchain_text_splitters/sentence_transformers_docs.md)
- **Arguments**: `self`, `text`

#### `_initialize_chunk_configuration`

- **Type**: function
- **Description**: Function: _initialize_chunk_configuration
- **Line**: 46
- **Reference**: [libs/text-splitters/langchain_text_splitters/sentence_transformers.py:46](../libs/text-splitters/langchain_text_splitters/sentence_transformers_docs.md)
- **Arguments**: `self`

#### `count_tokens`

- **Type**: function
- **Description**: Counts the number of tokens in the given text.

This method encodes the input text using a private `_encode` method and
calculates the total number of tokens in the encoded result.

Args:
    text: Th
- **Line**: 90
- **Reference**: [libs/text-splitters/langchain_text_splitters/sentence_transformers.py:90](../libs/text-splitters/langchain_text_splitters/sentence_transformers_docs.md)
- **Arguments**: `self`

#### `encode_strip_start_and_stop_token_ids`

- **Type**: function
- **Description**: Function: encode_strip_start_and_stop_token_ids
- **Line**: 78
- **Reference**: [libs/text-splitters/langchain_text_splitters/sentence_transformers.py:78](../libs/text-splitters/langchain_text_splitters/sentence_transformers_docs.md)
- **Arguments**: `text`

#### `split_text`

- **Type**: function
- **Description**: Splits the input text into smaller components by splitting text on tokens.

This method encodes the input text using a private `_encode` method, then
strips the start and stop token IDs from the encod
- **Line**: 63
- **Reference**: [libs/text-splitters/langchain_text_splitters/sentence_transformers.py:63](../libs/text-splitters/langchain_text_splitters/sentence_transformers_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_text_splitters.base.TextSplitter`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.base.TextSplitter

#### `langchain_text_splitters.base.Tokenizer`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.base.Tokenizer

#### `langchain_text_splitters.base.split_text_on_tokens`

- **Type**: import
- **Description**: Imported module or function: langchain_text_splitters.base.split_text_on_tokens

#### `sentence_transformers.SentenceTransformer`

- **Type**: import
- **Description**: Imported module or function: sentence_transformers.SentenceTransformer

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.cast`

- **Type**: import
- **Description**: Imported module or function: typing.cast

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Argument`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Counts`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Python`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Sentence`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `SentenceTransformer`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Splits`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Splitting`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `TextSplitter`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Tokenizer`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `_chunk_overlap`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `_max_length_equal_32_bit_integer`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `_model`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `calculated`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `calculates`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `cast`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `chunk_overlap`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `components`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `count`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `decode`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `derived`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `do_not_truncate`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `doesn`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `encode`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `encoded`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `encodes`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `encoding`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `except`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `found`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `from`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `given`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `ignore`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py

#### `ignores`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/sentence_transformers.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
