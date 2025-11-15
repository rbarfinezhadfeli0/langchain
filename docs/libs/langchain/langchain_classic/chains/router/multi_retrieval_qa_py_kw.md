# Keywords: libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py`.

---

### Classs

#### `MultiRetrievalQAChain`

- **Type**: class
- **Description**: Multi Retrieval QA Chain.

A multi-route chain that uses an LLM router chain to choose amongst retrieval
qa chains.
- **Line**: 27
- **Reference**: [libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py:27](../libs/langchain/langchain_classic/chains/router/multi_retrieval_qa_docs.md)
- **Methods**: `output_keys`, `from_retrievers`

### Functions

#### `from_retrievers`

- **Type**: function
- **Description**: Create a multi retrieval qa chain from an LLM and a default chain.

Args:
    llm: The language model to use.
    retriever_infos: Dictionaries containing retriever information.
    default_retriever:
- **Line**: 47
- **Reference**: [libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py:47](../libs/langchain/langchain_classic/chains/router/multi_retrieval_qa_docs.md)
- **Arguments**: `cls`, `llm`, `retriever_infos`, `default_retriever`, `default_prompt`, `default_chain`

#### `output_keys`

- **Type**: function
- **Description**: Function: output_keys
- **Line**: 43
- **Reference**: [libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py:43](../libs/langchain/langchain_classic/chains/router/multi_retrieval_qa_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `langchain_classic.chains.ConversationChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.ConversationChain

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.conversation.prompt.DEFAULT_TEMPLATE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.conversation.prompt.DEFAULT_TEMPLATE

#### `langchain_classic.chains.retrieval_qa.base.BaseRetrievalQA`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.retrieval_qa.base.BaseRetrievalQA

#### `langchain_classic.chains.retrieval_qa.base.RetrievalQA`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.retrieval_qa.base.RetrievalQA

#### `langchain_classic.chains.router.base.MultiRouteChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.router.base.MultiRouteChain

#### `langchain_classic.chains.router.llm_router.LLMRouterChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.router.llm_router.LLMRouterChain

#### `langchain_classic.chains.router.llm_router.RouterOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.router.llm_router.RouterOutputParser

#### `langchain_classic.chains.router.multi_retrieval_prompt.MULTI_RETRIEVAL_ROUTER_TEMPLATE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.router.multi_retrieval_prompt.MULTI_RETRIEVAL_ROUTER_TEMPLATE

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

#### `langchain_core.retrievers.BaseRetriever`

- **Type**: import
- **Description**: Imported module or function: langchain_core.retrievers.BaseRetriever

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing_extensions.override`

- **Type**: import
- **Description**: Imported module or function: typing_extensions.override

### Identifiers

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `BaseRetrievalQA`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `BaseRetriever`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `ConversationChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `Dictionaries`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `LLMRouterChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `LLMs`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `Multi`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `MultiRouteChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `NotImplementedError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `Retrieval`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `RetrievalQA`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `RouterOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `_default_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `amongst`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `arguments`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `avoid`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `been`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `behalf`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `candidate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `chains`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `changed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `choose`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `classmethod`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `collections`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `containing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `conversation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `conversation_llm`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `deciding`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `default`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py

#### `default_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_retrieval_qa.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
