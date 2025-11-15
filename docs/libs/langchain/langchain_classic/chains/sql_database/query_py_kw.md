# Keywords: libs/langchain/langchain_classic/chains/sql_database/query.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/sql_database/query.py`.

---

### Classs

#### `SQLInput`

- **Type**: class
- **Description**: Input for a SQL Chain.
- **Line**: 20
- **Reference**: [libs/langchain/langchain_classic/chains/sql_database/query.py:20](../libs/langchain/langchain_classic/chains/sql_database/query_docs.md)
- **Methods**: 

#### `SQLInputWithTables`

- **Type**: class
- **Description**: Input for a SQL Chain.
- **Line**: 26
- **Reference**: [libs/langchain/langchain_classic/chains/sql_database/query.py:26](../libs/langchain/langchain_classic/chains/sql_database/query_docs.md)
- **Methods**: 

### Functions

#### `_strip`

- **Type**: function
- **Description**: Function: _strip
- **Line**: 16
- **Reference**: [libs/langchain/langchain_classic/chains/sql_database/query.py:16](../libs/langchain/langchain_classic/chains/sql_database/query_docs.md)
- **Arguments**: `text`

#### `create_sql_query_chain`

- **Type**: function
- **Description**: Create a chain that generates SQL queries.

*Security Note*: This chain generates SQL queries for the given database.

    The SQLDatabase class provides a get_table_info method that can be used
    t
- **Line**: 33
- **Reference**: [libs/langchain/langchain_classic/chains/sql_database/query.py:33](../libs/langchain/langchain_classic/chains/sql_database/query_docs.md)
- **Arguments**: `llm`, `db`, `prompt`, `k`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `langchain_classic.chains.sql_database.prompt.PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.sql_database.prompt.PROMPT

#### `langchain_classic.chains.sql_database.prompt.SQL_PROMPTS`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.sql_database.prompt.SQL_PROMPTS

#### `langchain_community.utilities.sql_database.SQLDatabase`

- **Type**: import
- **Description**: Imported module or function: langchain_community.utilities.sql_database.SQLDatabase

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.StrOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.StrOutputParser

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.runnables.RunnablePassthrough`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.RunnablePassthrough

### Identifiers

#### `Answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `ChatOpenAI`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Chinook`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Control`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Full`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Given`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Here`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Only`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Optionally`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Otherwise`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `PROMPT`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `PromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Query`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Question`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Received`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `RunnablePassthrough`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `SQLDatabase`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `SQLQuery`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `SQLResult`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Security`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `StrOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Table`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `accessed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `along`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `answer`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py

#### `answers`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/sql_database/query.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
