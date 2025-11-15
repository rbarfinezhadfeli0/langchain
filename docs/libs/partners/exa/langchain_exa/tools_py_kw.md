# Keywords: libs/partners/exa/langchain_exa/tools.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/partners/exa/langchain_exa/tools.py`.

---

### Classs

#### `ExaFindSimilarResults`

- **Type**: class
- **Description**: Tool that queries the Metaphor Search API and gets back json.
- **Line**: 164
- **Reference**: [libs/partners/exa/langchain_exa/tools.py:164](../libs/partners/exa/langchain_exa/tools_docs.md)
- **Methods**: `validate_environment`, `_run`

#### `ExaSearchResults`

- **Type**: class
- **Description**: Exa Search tool.

Setup:
    Install `langchain-exa` and set environment variable `EXA_API_KEY`.

    ```bash
    pip install -U langchain-exa
    export EXA_API_KEY="your-api-key"
    ```

Instantiat
- **Line**: 21
- **Reference**: [libs/partners/exa/langchain_exa/tools.py:21](../libs/partners/exa/langchain_exa/tools_docs.md)
- **Methods**: `validate_environment`, `_run`

### Functions

#### `_run`

- **Type**: function
- **Description**: Use the tool.

Args:
    url: The URL to find similar pages for.
    num_results: The number of search results to return (1 to 100). Default: 10
    text_contents_options: How to set the page content 
- **Line**: 183
- **Reference**: [libs/partners/exa/langchain_exa/tools.py:183](../libs/partners/exa/langchain_exa/tools_docs.md)
- **Arguments**: `self`, `url`, `num_results`, `text_contents_options`, `highlights`, `include_domains`, `exclude_domains`, `start_crawl_date`, `end_crawl_date`, `start_published_date`, `end_published_date`, `exclude_source_domain`, `category`, `livecrawl`, `summary`, `run_manager`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `exa_py.Exa`

- **Type**: import
- **Description**: Imported module or function: exa_py.Exa

#### `exa_py.api.HighlightsContentsOptions`

- **Type**: import
- **Description**: Imported module or function: exa_py.api.HighlightsContentsOptions

#### `exa_py.api.TextContentsOptions`

- **Type**: import
- **Description**: Imported module or function: exa_py.api.TextContentsOptions

#### `langchain_core.callbacks.CallbackManagerForToolRun`

- **Type**: import
- **Description**: Imported module or function: langchain_core.callbacks.CallbackManagerForToolRun

#### `langchain_core.tools.BaseTool`

- **Type**: import
- **Description**: Imported module or function: langchain_core.tools.BaseTool

#### `langchain_exa._utilities.initialize_client`

- **Type**: import
- **Description**: Imported module or function: langchain_exa._utilities.initialize_client

#### `pydantic.Field`

- **Type**: import
- **Description**: Imported module or function: pydantic.Field

#### `pydantic.SecretStr`

- **Type**: import
- **Description**: Imported module or function: pydantic.SecretStr

#### `pydantic.model_validator`

- **Type**: import
- **Description**: Imported module or function: pydantic.model_validator

### Identifiers

#### `A002`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Actual`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `BaseTool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `CallbackManagerForToolRun`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Civil`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Date`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Default`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `E501`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Exception`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Field`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Filter`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Francisco`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `HighlightsContentsOptions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Input`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Instantiation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Invocation`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Metaphor`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Option`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Options`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Ordinary`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Output`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Scores`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Search`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `SearchResponse`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `SecretStr`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Setup`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Similar`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Sunrise`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Sunset`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `TextContentsOptions`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Title`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Tool`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `ToolCall`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `ToolMessage`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Validate`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Weather`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `YYYY`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py

#### `_utilities`

- **Type**: identifier
- **Description**: Identifier found in libs/partners/exa/langchain_exa/tools.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
