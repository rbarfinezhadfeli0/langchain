# Keywords: libs/langchain/langchain_classic/chains/natbot/crawler.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/langchain/langchain_classic/chains/natbot/crawler.py`.

---

### Classs

#### `Crawler`

- **Type**: class
- **Description**: A crawler for web pages.

**Security Note**: This is an implementation of a crawler that uses a browser via
    Playwright.

    This crawler can be used to load arbitrary webpages INCLUDING content
 
- **Line**: 46
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/crawler.py:46](../libs/langchain/langchain_classic/chains/natbot/crawler_docs.md)
- **Methods**: `__init__`, `go_to_page`, `scroll`, `click`, `type`, `enter`, `crawl`

#### `ElementInViewPort`

- **Type**: class
- **Description**: A typed dictionary containing information about elements in the viewport.
- **Line**: 31
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/crawler.py:31](../libs/langchain/langchain_classic/chains/natbot/crawler_docs.md)
- **Methods**: 

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize the crawler.
- **Line**: 64
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/crawler.py:64](../libs/langchain/langchain_classic/chains/natbot/crawler_docs.md)
- **Arguments**: `self`

#### `add_to_hash_tree`

- **Type**: function
- **Description**: Function: add_to_hash_tree
- **Line**: 255
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/crawler.py:255](../libs/langchain/langchain_classic/chains/natbot/crawler_docs.md)
- **Arguments**: `hash_tree`, `tag`, `node_id`, `node_name`, `parent_id`

#### `click`

- **Type**: function
- **Description**: Click on an element with the given id.

Args:
    id_: The id of the element to click on.
- **Line**: 112
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/crawler.py:112](../libs/langchain/langchain_classic/chains/natbot/crawler_docs.md)
- **Arguments**: `self`, `id_`

#### `convert_name`

- **Type**: function
- **Description**: Function: convert_name
- **Line**: 219
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/crawler.py:219](../libs/langchain/langchain_classic/chains/natbot/crawler_docs.md)
- **Arguments**: `node_name`, `has_click_handler`

#### `crawl`

- **Type**: function
- **Description**: Crawl the current page.

Returns:
    A list of the elements in the viewport.
- **Line**: 150
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/crawler.py:150](../libs/langchain/langchain_classic/chains/natbot/crawler_docs.md)
- **Arguments**: `self`

#### `enter`

- **Type**: function
- **Description**: Press the Enter key.
- **Line**: 146
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/crawler.py:146](../libs/langchain/langchain_classic/chains/natbot/crawler_docs.md)
- **Arguments**: `self`

#### `find_attributes`

- **Type**: function
- **Description**: Function: find_attributes
- **Line**: 235
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/crawler.py:235](../libs/langchain/langchain_classic/chains/natbot/crawler_docs.md)
- **Arguments**: `attributes`, `keys`

#### `go_to_page`

- **Type**: function
- **Description**: Navigate to the given URL.

Args:
    url: The URL to navigate to. If it does not contain a scheme, it will be
        prefixed with "http://".
- **Line**: 82
- **Reference**: [libs/langchain/langchain_classic/chains/natbot/crawler.py:82](../libs/langchain/langchain_classic/chains/natbot/crawler_docs.md)
- **Arguments**: `self`, `url`

### Imports

#### `logging`

- **Type**: import
- **Description**: Imported module or function: logging

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Browser`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `CDPSession`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Click`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Control`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Crawl`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `DOMSnapshot`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Enter`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `INCLUDING`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Inject`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Make`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Navigate`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Page`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Parsing`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Playwright`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Press`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Scroll`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Security`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Self`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `TODO`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `This`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `Type`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `TypedDict`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `__name__`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `access`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `ancestor_exception`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `ancestor_node`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `ancestor_node_key`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `anchor`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `anchor_ancestry`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `anchor_id`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `another`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `anything`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `application`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `arbitrary`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py

#### `aria`

- **Type**: identifier
- **Description**: Identifier found in libs/langchain/langchain_classic/chains/natbot/crawler.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
