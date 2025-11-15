# Keywords: libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/elasticsearch_database/base.py`.

---

### Classs

#### `ElasticsearchDatabaseChain`

- **Type**: class
- **Description**: Chain for interacting with Elasticsearch Database.

Example:
    ```python
    from langchain_classic.chains import ElasticsearchDatabaseChain
    from langchain_openai import OpenAI
    from elastics
- **Line**: 28
- **Reference**: [libs/langchain/langchain_classic/chains/elasticsearch_database/base.py:28](../libs/langchain/langchain_classic/chains/elasticsearch_database/base_docs.md)
- **Methods**: `_validate_indices`, `input_keys`, `output_keys`, `_list_indices`, `_get_indices_infos`, `_search`, `_call`, `_chain_type`, `from_llm`

### Functions

#### `_call`

- **Type**: function
- **Description**: Function: _call
- **Line**: 116
- **Reference**: [libs/langchain/langchain_classic/chains/elasticsearch_database/base.py:116](../libs/langchain/langchain_classic/chains/elasticsearch_database/base_docs.md)
- **Arguments**: `self`, `inputs`, `run_manager`

#### `_chain_type`

- **Type**: function
- **Description**: Function: _chain_type
- **Line**: 173
- **Reference**: [libs/langchain/langchain_classic/chains/elasticsearch_database/base.py:173](../libs/langchain/langchain_classic/chains/elasticsearch_database/base_docs.md)
- **Arguments**: `self`

#### `_get_indices_infos`

- **Type**: function
- **Description**: Function: _get_indices_infos
- **Line**: 94
- **Reference**: [libs/langchain/langchain_classic/chains/elasticsearch_database/base.py:94](../libs/langchain/langchain_classic/chains/elasticsearch_database/base_docs.md)
- **Arguments**: `self`, `indices`

#### `_list_indices`

- **Type**: function
- **Description**: Function: _list_indices
- **Line**: 82
- **Reference**: [libs/langchain/langchain_classic/chains/elasticsearch_database/base.py:82](../libs/langchain/langchain_classic/chains/elasticsearch_database/base_docs.md)
- **Arguments**: `self`

#### `_search`

- **Type**: function
- **Description**: Function: _search
- **Line**: 112
- **Reference**: [libs/langchain/langchain_classic/chains/elasticsearch_database/base.py:112](../libs/langchain/langchain_classic/chains/elasticsearch_database/base_docs.md)
- **Arguments**: `self`, `indices`, `query`

#### `_validate_indices`

- **Type**: function
- **Description**: Function: _validate_indices
- **Line**: 64
- **Reference**: [libs/langchain/langchain_classic/chains/elasticsearch_database/base.py:64](../libs/langchain/langchain_classic/chains/elasticsearch_database/base_docs.md)
- **Arguments**: `self`

#### `from_llm`

- **Type**: function
- **Description**: Convenience method to construct ElasticsearchDatabaseChain from an LLM.

Args:
    llm: The language model to use.
    database: The Elasticsearch db.
    query_prompt: The prompt to use for query con
- **Line**: 177
- **Reference**: [libs/langchain/langchain_classic/chains/elasticsearch_database/base.py:177](../libs/langchain/langchain_classic/chains/elasticsearch_database/base_docs.md)
- **Arguments**: `cls`, `llm`, `database`

#### `input_keys`

- **Type**: function
- **Description**: Return the singular input key.
- **Line**: 71
- **Reference**: [libs/langchain/langchain_classic/chains/elasticsearch_database/base.py:71](../libs/langchain/langchain_classic/chains/elasticsearch_database/base_docs.md)
- **Arguments**: `self`

#### `output_keys`

- **Type**: function
- **Description**: Return the singular output key.
- **Line**: 76
- **Reference**: [libs/langchain/langchain_classic/chains/elasticsearch_database/base.py:76](../libs/langchain/langchain_classic/chains/elasticsearch_database/base_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `elasticsearch.Elasticsearch`

- **Type**: import
- **Description**: Imported module or function: elasticsearch.Elasticsearch

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.elasticsearch_database.prompts.ANSWER_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.elasticsearch_database.prompts.ANSWER_PROMPT

#### `langchain_classic.chains.elasticsearch_database.prompts.DSL_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.elasticsearch_database.prompts.DSL_PROMPT

#### `langchain_core.callbacks.CallbackManagerForChainRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForChainRun

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.output_parsers.json.SimpleJsonOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.json.SimpleJsonOutputParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `pydantic.ConfigDict`

- **Type**: import
- **Description**: Imported module or function: pydantic.ConfigDict

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

#### `typing_extensions.Self`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.Self

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `CallbackManagerForChainRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Cannot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Convenience`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Database`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Elasticsearch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Number`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `OpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `SimpleJsonOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `_run_manager`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `_source`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `after`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `all_indices`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `along`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `answer_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `answer_inputs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `answer_prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `answering`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `arbitrary_types_allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `attr`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `body`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `both`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py

#### `callbacks`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/elasticsearch_database/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
