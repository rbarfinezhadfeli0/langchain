# Keywords: libs/core/langchain_core/runnables/graph_mermaid.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/graph_mermaid.py`.

---

### Functions

#### `_generate_mermaid_graph_styles`

- **Type**: function
- **Description**: Generates Mermaid graph styles for different node types.
- **Line**: 267
- **Reference**: [libs/core/langchain_core/runnables/graph_mermaid.py:267](../libs/core/langchain_core/runnables/graph_mermaid_docs.md)
- **Arguments**: `node_colors`

#### `_render_mermaid_using_api`

- **Type**: function
- **Description**: Renders Mermaid graph using the Mermaid.INK API.
- **Line**: 400
- **Reference**: [libs/core/langchain_core/runnables/graph_mermaid.py:400](../libs/core/langchain_core/runnables/graph_mermaid_docs.md)
- **Arguments**: `mermaid_syntax`

#### `_to_safe_id`

- **Type**: function
- **Description**: Convert a string into a Mermaid-compatible node id.

Keep [a-zA-Z0-9_-] characters unchanged.
Map every other character -> backslash + lowercase hex codepoint.

Result is guaranteed to be unique and M
- **Line**: 253
- **Reference**: [libs/core/langchain_core/runnables/graph_mermaid.py:253](../libs/core/langchain_core/runnables/graph_mermaid_docs.md)
- **Arguments**: `label`

#### `add_subgraph`

- **Type**: function
- **Description**: Function: add_subgraph
- **Line**: 167
- **Reference**: [libs/core/langchain_core/runnables/graph_mermaid.py:167](../libs/core/langchain_core/runnables/graph_mermaid_docs.md)
- **Arguments**: `edges`, `prefix`

#### `draw_mermaid`

- **Type**: function
- **Description**: Draws a Mermaid graph using the provided graph data.

Args:
    nodes: List of node ids.
    edges: List of edges, object with a source, target and data.
    first_node: Id of the first node.
    last
- **Line**: 44
- **Reference**: [libs/core/langchain_core/runnables/graph_mermaid.py:44](../libs/core/langchain_core/runnables/graph_mermaid_docs.md)
- **Arguments**: `nodes`, `edges`

#### `draw_mermaid_png`

- **Type**: function
- **Description**: Draws a Mermaid graph as PNG using provided syntax.

Args:
    mermaid_syntax: Mermaid graph syntax.
    output_file_path: Path to save the PNG image.
    draw_method: Method to draw the graph.
    ba
- **Line**: 275
- **Reference**: [libs/core/langchain_core/runnables/graph_mermaid.py:275](../libs/core/langchain_core/runnables/graph_mermaid_docs.md)
- **Arguments**: `mermaid_syntax`, `output_file_path`, `draw_method`, `background_color`, `padding`, `max_retries`, `retry_delay`, `base_url`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `asyncio`

- **Type**: import
- **Description**: Imported module or function: asyncio

#### `base64`

- **Type**: import
- **Description**: Imported module or function: base64

#### `dataclasses.asdict`

- **Type**: import
- **Description**: Imported module or function: dataclasses.asdict

### Identifiers

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Background`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Base`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Curve`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `CurveStyle`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Delay`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Draws`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Edge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Exponential`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Failed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Found`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Generates`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Group`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Helper`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Initialize`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Keep`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `LINEAR`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Literal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Maximum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Mermaid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `MermaidDrawMethod`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Method`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Node`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `NodeStyles`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `PYPPETEER`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Padding`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Path`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Please`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Pyppeteer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Recursively`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Render`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Renders`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `RequestException`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Result`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `S311`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Setup`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Split`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py

#### `Start`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_mermaid.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
