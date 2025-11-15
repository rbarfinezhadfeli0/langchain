# Keywords: libs/langchain/langchain_classic/chains/query_constructor/base.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/query_constructor/base.py`.

---

### Classs

#### `StructuredQueryOutputParser`

- **Type**: class
- **Description**: Output parser that parses a structured query.
- **Line**: 44
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/base.py:44](../libs/langchain/langchain_classic/chains/query_constructor/base_docs.md)
- **Methods**: `parse`, `from_components`

### Functions

#### `_format_attribute_info`

- **Type**: function
- **Description**: Function: _format_attribute_info
- **Line**: 170
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/base.py:170](../libs/langchain/langchain_classic/chains/query_constructor/base_docs.md)
- **Arguments**: `info`

#### `ast_parse`

- **Type**: function
- **Description**: Function: ast_parse
- **Line**: 93
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/base.py:93](../libs/langchain/langchain_classic/chains/query_constructor/base_docs.md)
- **Arguments**: `raw_filter`

#### `construct_examples`

- **Type**: function
- **Description**: Construct examples from input-output pairs.

Args:
    input_output_pairs: Sequence of input-output pairs.

Returns:
    List of examples.
- **Line**: 178
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/base.py:178](../libs/langchain/langchain_classic/chains/query_constructor/base_docs.md)
- **Arguments**: `input_output_pairs`

#### `fix_filter_directive`

- **Type**: function
- **Description**: Fix invalid filter directive.

Args:
    filter: Filter directive to fix.
    allowed_comparators: allowed comparators. Defaults to all comparators.
    allowed_operators: allowed operators. Defaults 
- **Line**: 114
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/base.py:114](../libs/langchain/langchain_classic/chains/query_constructor/base_docs.md)
- **Arguments**: `filter`

#### `from_components`

- **Type**: function
- **Description**: Create a structured query output parser from components.

Args:
    allowed_comparators: allowed comparators
    allowed_operators: allowed operators
    allowed_attributes: allowed attributes
    fix
- **Line**: 72
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/base.py:72](../libs/langchain/langchain_classic/chains/query_constructor/base_docs.md)
- **Arguments**: `cls`, `allowed_comparators`, `allowed_operators`, `allowed_attributes`, `fix_invalid`

#### `get_query_constructor_prompt`

- **Type**: function
- **Description**: Create query construction prompt.

Args:
    document_contents: The contents of the document to be queried.
    attribute_info: A list of AttributeInfo objects describing
        the attributes of the
- **Line**: 201
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/base.py:201](../libs/langchain/langchain_classic/chains/query_constructor/base_docs.md)
- **Arguments**: `document_contents`, `attribute_info`

#### `load_query_constructor_chain`

- **Type**: function
- **Description**: Load a query constructor chain.

Args:
    llm: BaseLanguageModel to use for the chain.
    document_contents: The contents of the document to be queried.
    attribute_info: Sequence of attributes in
- **Line**: 273
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/base.py:273](../libs/langchain/langchain_classic/chains/query_constructor/base_docs.md)
- **Arguments**: `llm`, `document_contents`, `attribute_info`, `examples`, `allowed_comparators`, `allowed_operators`, `enable_limit`, `schema_prompt`

#### `load_query_constructor_runnable`

- **Type**: function
- **Description**: Load a query constructor runnable chain.

Args:
    llm: BaseLanguageModel to use for the chain.
    document_contents: Description of the page contents of the document to be
        queried.
    attr
- **Line**: 326
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/base.py:326](../libs/langchain/langchain_classic/chains/query_constructor/base_docs.md)
- **Arguments**: `llm`, `document_contents`, `attribute_info`

#### `parse`

- **Type**: function
- **Description**: Function: parse
- **Line**: 51
- **Reference**: [libs/langchain/langchain_classic/chains/query_constructor/base.py:51](../libs/langchain/langchain_classic/chains/query_constructor/base_docs.md)
- **Arguments**: `self`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Callable`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Callable

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `json`

- **Type**: import
- **Description**: Imported module or function: json

#### `langchain_classic.chains.llm.LLMChain`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.llm.LLMChain

#### `langchain_classic.chains.query_constructor.parser.get_parser`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.parser.get_parser

#### `langchain_classic.chains.query_constructor.prompt.DEFAULT_EXAMPLES`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.prompt.DEFAULT_EXAMPLES

#### `langchain_classic.chains.query_constructor.prompt.DEFAULT_PREFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.prompt.DEFAULT_PREFIX

#### `langchain_classic.chains.query_constructor.prompt.DEFAULT_SCHEMA_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.prompt.DEFAULT_SCHEMA_PROMPT

#### `langchain_classic.chains.query_constructor.prompt.DEFAULT_SUFFIX`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.prompt.DEFAULT_SUFFIX

#### `langchain_classic.chains.query_constructor.prompt.EXAMPLES_WITH_LIMIT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.prompt.EXAMPLES_WITH_LIMIT

#### `langchain_classic.chains.query_constructor.prompt.EXAMPLE_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.prompt.EXAMPLE_PROMPT

#### `langchain_classic.chains.query_constructor.prompt.PREFIX_WITH_DATA_SOURCE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.prompt.PREFIX_WITH_DATA_SOURCE

#### `langchain_classic.chains.query_constructor.prompt.SCHEMA_WITH_LIMIT_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.prompt.SCHEMA_WITH_LIMIT_PROMPT

#### `langchain_classic.chains.query_constructor.prompt.SUFFIX_WITHOUT_DATA_SOURCE`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.prompt.SUFFIX_WITHOUT_DATA_SOURCE

#### `langchain_classic.chains.query_constructor.prompt.USER_SPECIFIED_EXAMPLE_PROMPT`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.prompt.USER_SPECIFIED_EXAMPLE_PROMPT

#### `langchain_classic.chains.query_constructor.schema.AttributeInfo`

- **Type**: import
- **Description**: Imported module or function: langchain_classic.chains.query_constructor.schema.AttributeInfo

#### `langchain_core._api.deprecated`

- **Type**: import
- **Description**: Imported module or function: langchain_core._api.deprecated

#### `langchain_core.exceptions.OutputParserException`

- **Type**: import
- **Description**: Imported module or function: langchain_core.exceptions.OutputParserException

#### `langchain_core.language_models.BaseLanguageModel`

- **Type**: import
- **Description**: Imported module or function: langchain_core.language_models.BaseLanguageModel

#### `langchain_core.output_parsers.BaseOutputParser`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.BaseOutputParser

#### `langchain_core.output_parsers.json.parse_and_check_json_markdown`

- **Type**: import
- **Description**: Imported module or function: langchain_core.output_parsers.json.parse_and_check_json_markdown

#### `langchain_core.prompts.BasePromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.BasePromptTemplate

#### `langchain_core.prompts.few_shot.FewShotPromptTemplate`

- **Type**: import
- **Description**: Imported module or function: langchain_core.prompts.few_shot.FewShotPromptTemplate

#### `langchain_core.runnables.Runnable`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.Runnable

#### `langchain_core.structured_query.Comparator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.structured_query.Comparator

#### `langchain_core.structured_query.Comparison`

- **Type**: import
- **Description**: Imported module or function: langchain_core.structured_query.Comparison

#### `langchain_core.structured_query.FilterDirective`

- **Type**: import
- **Description**: Imported module or function: langchain_core.structured_query.FilterDirective

#### `langchain_core.structured_query.Operation`

- **Type**: import
- **Description**: Imported module or function: langchain_core.structured_query.Operation

#### `langchain_core.structured_query.Operator`

- **Type**: import
- **Description**: Imported module or function: langchain_core.structured_query.Operator

#### `langchain_core.structured_query.StructuredQuery`

- **Type**: import
- **Description**: Imported module or function: langchain_core.structured_query.StructuredQuery

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `AttributeInfo`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `BaseLanguageModel`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `BaseOutputParser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `BasePromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Chain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Comparator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Comparison`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Construct`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Description`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `FewShotPromptTemplate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `FilterDirective`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Fixed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `LLMChain`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Load`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Operation`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Operator`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `OutputParserException`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Parsing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Prompt`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `StructuredQuery`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `_api`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `_input`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `ainfo`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `allowed_attributes`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `allowed_comparators`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `allowed_keys`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py

#### `allowed_operators`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/query_constructor/base.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
