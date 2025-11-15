# Keywords: libs/text-splitters/langchain_text_splitters/html.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/text-splitters/langchain_text_splitters/html.py`.

---

### Classs

#### `ElementType`

- **Type**: class
- **Description**: Element type as typed dict.
- **Line**: 53
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:53](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Methods**: 

#### `HTMLHeaderTextSplitter`

- **Type**: class
- **Description**: Split HTML content into structured Documents based on specified headers.

Splits HTML content by detecting specified header tags and creating hierarchical
`Document` objects that reflect the semantic 
- **Line**: 83
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:83](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Methods**: `__init__`, `split_text`, `split_text_from_url`, `split_text_from_file`, `_generate_documents`

#### `HTMLSectionSplitter`

- **Type**: class
- **Description**: Splitting HTML files based on specified tag and font sizes.

Requires `lxml` package.
- **Line**: 338
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:338](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Methods**: `__init__`, `split_documents`, `split_text`, `create_documents`, `split_html_by_headers`, `convert_possible_tags_to_header`, `split_text_from_file`

#### `HTMLSemanticPreservingSplitter`

- **Type**: class
- **Description**: Split HTML content preserving semantic structure.

Splits HTML content by headers into generalized chunks, preserving semantic
structure. If chunks exceed the maximum chunk size, it uses
RecursiveChar
- **Line**: 519
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:519](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Methods**: `__init__`, `split_text`, `transform_documents`, `_process_media`, `_process_links`, `_filter_tags`, `_normalize_and_clean_text`, `_process_html`, `_create_documents`, `_further_split_chunk`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initialize splitter.

Args:
    headers_to_split_on: HTML headers (e.g., `h1`, `h2`)
        that define content sections.
    max_chunk_size: Maximum size for each chunk, with allowance for
        e
- **Line**: 561
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:561](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `self`, `headers_to_split_on`

#### `_create_documents`

- **Type**: function
- **Description**: Creates Document objects from the provided headers, content, and elements.

Args:
    headers: The headers to attach as metadata to the Document.
    content: The content of the Document.
    preserve
- **Line**: 935
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:935](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `self`, `headers`, `content`, `preserved_elements`

#### `_filter_tags`

- **Type**: function
- **Description**: Filters the HTML content based on the allowlist and denylist tags.

Args:
    soup: Parsed HTML content using BeautifulSoup.
- **Line**: 762
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:762](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `self`, `soup`

#### `_find_all_strings`

- **Type**: function
- **Description**: Function: _find_all_strings
- **Line**: 66
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:66](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `tag`

#### `_find_all_tags`

- **Type**: function
- **Description**: Function: _find_all_tags
- **Line**: 74
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:74](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `tag`

#### `_further_split_chunk`

- **Type**: function
- **Description**: Further splits the content into smaller chunks.

Args:
    content: The content to be split.
    metadata: Metadata to attach to each chunk.
    preserved_elements: Preserved elements to be reinserted
- **Line**: 959
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:959](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `self`, `content`, `metadata`, `preserved_elements`

#### `_generate_documents`

- **Type**: function
- **Description**: Private method that performs a DFS traversal over the DOM and yields.

Document objects on-the-fly. This approach maintains the same splitting
logic (headers vs. non-headers, chunking, etc.) while wal
- **Line**: 223
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:223](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `self`, `html_content`

#### `_get_element_text`

- **Type**: function
- **Description**: Recursively extracts and processes the text of an element.

Applies custom handlers where applicable, and ensures correct spacing.

Args:
    element: The HTML element to process.

Returns:
    The pr
- **Line**: 813
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:813](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `element`

#### `_normalize_and_clean_text`

- **Type**: function
- **Description**: Normalizes the text by removing extra spaces and newlines.

Args:
    text: The text to be normalized.

Returns:
    The normalized text.
- **Line**: 777
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:777](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `self`, `text`

#### `_process_element`

- **Type**: function
- **Description**: Function: _process_element
- **Line**: 843
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:843](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `element`, `documents`, `current_headers`, `current_content`, `preserved_elements`, `placeholder_count`

#### `_process_html`

- **Type**: function
- **Description**: Processes the HTML content using BeautifulSoup and splits it using headers.

Args:
    soup: Parsed HTML content using BeautifulSoup.

Returns:
    A list of `Document` objects containing the split co
- **Line**: 798
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:798](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `self`, `soup`

#### `_process_links`

- **Type**: function
- **Description**: Processes the links in the HTML content.

Args:
    soup: Parsed HTML content using BeautifulSoup.
- **Line**: 748
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:748](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `self`, `soup`

#### `_process_media`

- **Type**: function
- **Description**: Processes the media elements.

Process elements in the HTML content by wrapping them in a <media-wrapper> tag
and converting them to Markdown format.

Args:
    soup: Parsed HTML content using Beautif
- **Line**: 715
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:715](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `self`, `soup`

#### `_reinsert_preserved_elements`

- **Type**: function
- **Description**: Reinserts preserved elements into the content into their original positions.

Args:
    content: The content where placeholders need to be replaced.
    preserved_elements: Preserved elements to be re
- **Line**: 989
- **Reference**: [libs/text-splitters/langchain_text_splitters/html.py:989](../libs/text-splitters/langchain_text_splitters/html_docs.md)
- **Arguments**: `self`, `content`, `preserved_elements`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `bs4.BeautifulSoup`

- **Type**: import
- **Description**: Imported module or function: bs4.BeautifulSoup

#### `bs4.Tag`

- **Type**: import
- **Description**: Imported module or function: bs4.Tag

#### `bs4.element.NavigableString`

- **Type**: import
- **Description**: Imported module or function: bs4.element.NavigableString

#### `bs4.element.PageElement`

- **Type**: import
- **Description**: Imported module or function: bs4.element.PageElement

#### `bs4.element.ResultSet`

- **Type**: import
- **Description**: Imported module or function: bs4.element.ResultSet

### Identifiers

#### `Accumulate`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Added`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Additional`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Allowed`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Always`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Applies`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Apply`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Background`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `BaseDocumentTransformer`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `BeautifulSoup`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Conclusion`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Converts`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Could`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Creates`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Custom`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `D214`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Define`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Delimiters`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Determine`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Document`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Documents`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Each`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Element`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `ElementTree`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Fetch`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Filters`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Final`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Finalize`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Further`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `HTML`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `HTMLParser`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `HTTP`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Handle`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Header`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Introduction`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Iterable`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Iterator`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py

#### `Main`

- **Type**: identifier
- **Description**: Identifier found in libs/text-splitters/langchain_text_splitters/html.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
