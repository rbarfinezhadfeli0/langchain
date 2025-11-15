# Keywords: libs/langchain/langchain_classic/chains/router/multi_prompt.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/router/multi_prompt.py`.

---

### Classs

#### `MultiPromptChain`

- **Type**: class
- **Description**: A multi-route chain that uses an LLM router chain to choose amongst prompts.

This class is deprecated. See below for a replacement, which offers several
benefits, including streaming and batch suppor
- **Line**: 33
- **Reference**: [libs/langchain/langchain_classic/chains/router/multi_prompt.py:33](../libs/langchain/langchain_classic/chains/router/multi_prompt_docs.md)
- **Methods**: `output_keys`, `from_prompts`

### Functions

#### `from_prompts`

- **Type**: function
- **Description**: Convenience constructor for instantiating from destination prompts.
- **Line**: 158
- **Reference**: [libs/langchain/langchain_classic/chains/router/multi_prompt.py:158](../libs/langchain/langchain_classic/chains/router/multi_prompt_docs.md)
- **Arguments**: `cls`, `llm`, `prompt_infos`, `default_chain`

#### `output_keys`

- **Type**: function
- **Description**: Function: output_keys
- **Line**: 154
- **Reference**: [libs/langchain/langchain_classic/chains/router/multi_prompt.py:154](../libs/langchain/langchain_classic/chains/router/multi_prompt_docs.md)
- **Arguments**: `self`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_classic.chains.ConversationChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.ConversationChain

#### `langchain_classic.chains.base.Chain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.base.Chain

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.chains.router.base.MultiRouteChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.router.base.MultiRouteChain

#### `langchain_classic.chains.router.llm_router.LLMRouterChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.router.llm_router.LLMRouterChain

#### `langchain_classic.chains.router.llm_router.RouterOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.router.llm_router.RouterOutputParser

#### `langchain_classic.chains.router.multi_prompt_prompt.MULTI_PROMPT_ROUTER_TEMPLATE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.router.multi_prompt_prompt.MULTI_PROMPT_ROUTER_TEMPLATE

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.prompts.PromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.PromptTemplate

### Identifiers

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Below`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `ChatPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Convenience`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `ConversationChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Define`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Finally`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `LLMRouterChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `LangGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `MultiRouteChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Next`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Route`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `RouteQuery`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `RouterOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `RunnableConfig`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `START`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `Select`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `State`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `StateGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `These`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `_default_chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `add_conditional_edges`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `add_edge`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `add_node`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `advantage`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `ainvoke`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `alongside`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `amongst`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `animal`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `animals`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `assemble`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `async`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `await`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py

#### `base`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/router/multi_prompt.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
