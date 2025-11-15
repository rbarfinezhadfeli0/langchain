# Keywords: libs/langchain/langchain_classic/retrievers/self_query/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/retrievers/self_query/base.py`.

---

### Classs

#### `SelfQueryRetriever`

- **Type**: class
- **Description**: Self Query Retriever.

Retriever that uses a vector store and an LLM to generate the vector store queries.
- **Line**: 237
- **Reference**: [libs/langchain/langchain_classic/retrievers/self_query/base.py:237](../libs/langchain/langchain_classic/retrievers/self_query/base_docs.md)
- **Methods**: `validate_translator`, `llm_chain`, `_prepare_query`, `_get_docs_with_query`, `_get_relevant_documents`, `from_llm`

### Functions

#### `_get_builtin_translator`

- **Type**: function
- **Description**: Get the translator class corresponding to the vector store class.
- **Line**: 29
- **Reference**: [libs/langchain/langchain_classic/retrievers/self_query/base.py:29](../libs/langchain/langchain_classic/retrievers/self_query/base_docs.md)
- **Arguments**: `vectorstore`

#### `_get_docs_with_query`

- **Type**: function
- **Description**: Function: _get_docs_with_query
- **Line**: 295
- **Reference**: [libs/langchain/langchain_classic/retrievers/self_query/base.py:295](../libs/langchain/langchain_classic/retrievers/self_query/base_docs.md)
- **Arguments**: `self`, `query`, `search_kwargs`

#### `_get_relevant_documents`

- **Type**: function
- **Description**: Function: _get_relevant_documents
- **Line**: 310
- **Reference**: [libs/langchain/langchain_classic/retrievers/self_query/base.py:310](../libs/langchain/langchain_classic/retrievers/self_query/base_docs.md)
- **Arguments**: `self`, `query`

#### `_prepare_query`

- **Type**: function
- **Description**: Function: _prepare_query
- **Line**: 280
- **Reference**: [libs/langchain/langchain_classic/retrievers/self_query/base.py:280](../libs/langchain/langchain_classic/retrievers/self_query/base_docs.md)
- **Arguments**: `self`, `query`, `structured_query`

#### `from_llm`

- **Type**: function
- **Description**: Create a SelfQueryRetriever from an LLM and a vector store.

Args:
    llm: The language model to use for generating queries.
    vectorstore: The vector store to use for retrieving documents.
    doc
- **Line**: 342
- **Reference**: [libs/langchain/langchain_classic/retrievers/self_query/base.py:342](../libs/langchain/langchain_classic/retrievers/self_query/base_docs.md)
- **Arguments**: `cls`, `llm`, `vectorstore`, `document_contents`, `metadata_field_info`, `structured_query_translator`, `chain_kwargs`, `enable_limit`, `use_original_query`

### Imports

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `langchain_astradb.vectorstores.AstraDBVectorStore`

- **Type**: import
- **Description**: Imported module or function: langchain_astradb.vectorstores.AstraDBVectorStore

#### `langchain_chroma.Chroma`

- **Type**: import
- **Description**: Imported module or function: langchain_chroma.Chroma

#### `langchain_classic.chains.query_constructor.base.load_query_constructor_runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.base.load_query_constructor_runnable

#### `langchain_classic.chains.query_constructor.schema.AttributeInfo`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.schema.AttributeInfo

#### `langchain_community`

- **Type**: import
- **Description**: Imported module or function: langchain_community

#### `langchain_community.query_constructors.astradb.AstraDBTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.astradb.AstraDBTranslator

#### `langchain_community.query_constructors.chroma.ChromaTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.chroma.ChromaTranslator

#### `langchain_community.query_constructors.dashvector.DashvectorTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.dashvector.DashvectorTranslator

#### `langchain_community.query_constructors.databricks_vector_search.DatabricksVectorSearchTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.databricks_vector_search.DatabricksVectorSearchTranslator

#### `langchain_community.query_constructors.deeplake.DeepLakeTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.deeplake.DeepLakeTranslator

#### `langchain_community.query_constructors.dingo.DingoDBTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.dingo.DingoDBTranslator

#### `langchain_community.query_constructors.elasticsearch.ElasticsearchTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.elasticsearch.ElasticsearchTranslator

#### `langchain_community.query_constructors.hanavector.HanaTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.hanavector.HanaTranslator

#### `langchain_community.query_constructors.milvus.MilvusTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.milvus.MilvusTranslator

#### `langchain_community.query_constructors.mongodb_atlas.MongoDBAtlasTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.mongodb_atlas.MongoDBAtlasTranslator

#### `langchain_community.query_constructors.myscale.MyScaleTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.myscale.MyScaleTranslator

#### `langchain_community.query_constructors.neo4j.Neo4jTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.neo4j.Neo4jTranslator

#### `langchain_community.query_constructors.opensearch.OpenSearchTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.opensearch.OpenSearchTranslator

#### `langchain_community.query_constructors.pgvector.PGVectorTranslator`

- **Type**: import
- **Description**: Imported module or function: langchain_community.query_constructors.pgvector.PGVectorTranslator

### Identifiers

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `AstraDB`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `AstraDBTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `AstraDBVectorStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `AsyncCallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `AttributeInfo`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `CallbackManagerForRetrieverRun`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Chroma`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `ChromaTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `CommunityChroma`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `CommunityMongoDBAtlasVectorSearch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `CommunityPinecone`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `ConfigDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `DashVector`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `DashvectorTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `DatabricksVectorSearch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `DatabricksVectorSearchTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `DeepLake`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `DeepLakeTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Dingo`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `DingoDBTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `ElasticsearchStore`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `ElasticsearchStoreCommunity`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `ElasticsearchTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `F401`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Generated`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `HanaDB`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `HanaTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Keyword`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Metadata`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Milvus`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `MilvusTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `MongoDBAtlasTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `MongoDBAtlasVectorSearch`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `MyScale`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `MyScaleTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py

#### `Neo4jTranslator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/retrievers/self_query/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
