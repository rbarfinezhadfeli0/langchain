# Keywords: libs/core/langchain_core/runnables/graph_png.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/graph_png.py`.

---

### Classs

#### `PngDrawer`

- **Type**: class
- **Description**: Helper class to draw a state graph into a PNG file.

It requires `graphviz` and `pygraphviz` to be installed.

Example:
    ```python
    drawer = PngDrawer()
    drawer.draw(state_graph, "graph.png")
- **Line**: 16
- **Reference**: [libs/core/langchain_core/runnables/graph_png.py:16](../libs/core/langchain_core/runnables/graph_png_docs.md)
- **Methods**: `__init__`, `get_node_label`, `get_edge_label`, `add_node`, `add_edge`, `draw`, `add_nodes`, `add_subgraph`, `add_edges`, `update_styles`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Initializes the PNG drawer.

Args:
    fontname: The font to use for the labels. Defaults to "arial".
    labels: A dictionary of label overrides. The dictionary
        should have the following form
- **Line**: 28
- **Reference**: [libs/core/langchain_core/runnables/graph_png.py:28](../libs/core/langchain_core/runnables/graph_png_docs.md)
- **Arguments**: `self`, `fontname`, `labels`

#### `add_edge`

- **Type**: function
- **Description**: Adds an edge to the graph.

Args:
    viz: The graphviz object.
    source: The source node.
    target: The target node.
    label: The label for the edge.
    conditional: Whether the edge is condit
- **Line**: 94
- **Reference**: [libs/core/langchain_core/runnables/graph_png.py:94](../libs/core/langchain_core/runnables/graph_png_docs.md)
- **Arguments**: `self`, `viz`, `source`, `target`, `label`, `conditional`

#### `add_edges`

- **Type**: function
- **Description**: Add edges to the graph.

Args:
    viz: The graphviz object.
    graph: The graph to draw.
- **Line**: 192
- **Reference**: [libs/core/langchain_core/runnables/graph_png.py:192](../libs/core/langchain_core/runnables/graph_png_docs.md)
- **Arguments**: `self`, `viz`, `graph`

#### `add_node`

- **Type**: function
- **Description**: Adds a node to the graph.

Args:
    viz: The graphviz object.
    node: The node to add.
- **Line**: 78
- **Reference**: [libs/core/langchain_core/runnables/graph_png.py:78](../libs/core/langchain_core/runnables/graph_png_docs.md)
- **Arguments**: `self`, `viz`, `node`

#### `add_nodes`

- **Type**: function
- **Description**: Add nodes to the graph.

Args:
    viz: The graphviz object.
    graph: The graph to draw.
- **Line**: 156
- **Reference**: [libs/core/langchain_core/runnables/graph_png.py:156](../libs/core/langchain_core/runnables/graph_png_docs.md)
- **Arguments**: `self`, `viz`, `graph`

#### `add_subgraph`

- **Type**: function
- **Description**: Add subgraphs to the graph.

Args:
    viz: The graphviz object.
    nodes: The nodes to add.
    parent_prefix: The prefix of the parent subgraph.
- **Line**: 166
- **Reference**: [libs/core/langchain_core/runnables/graph_png.py:166](../libs/core/langchain_core/runnables/graph_png_docs.md)
- **Arguments**: `self`, `viz`, `nodes`, `parent_prefix`

#### `draw`

- **Type**: function
- **Description**: Draw the given state graph into a PNG file.

Requires `graphviz` and `pygraphviz` to be installed.

Args:
    graph: The graph to draw
    output_path: The path to save the PNG. If `None`, PNG bytes a
- **Line**: 120
- **Reference**: [libs/core/langchain_core/runnables/graph_png.py:120](../libs/core/langchain_core/runnables/graph_png_docs.md)
- **Arguments**: `self`, `graph`, `output_path`

#### `get_edge_label`

- **Type**: function
- **Description**: Returns the label to use for an edge.

Args:
    label: The original label.

Returns:
    The new label.
- **Line**: 66
- **Reference**: [libs/core/langchain_core/runnables/graph_png.py:66](../libs/core/langchain_core/runnables/graph_png_docs.md)
- **Arguments**: `self`, `label`

#### `get_node_label`

- **Type**: function
- **Description**: Returns the label to use for a node.

Args:
    label: The original label.

Returns:
    The new label.
- **Line**: 54
- **Reference**: [libs/core/langchain_core/runnables/graph_png.py:54](../libs/core/langchain_core/runnables/graph_png_docs.md)
- **Arguments**: `self`, `label`

#### `update_styles`

- **Type**: function
- **Description**: Update the styles of the entrypoint and END nodes.

Args:
    viz: The graphviz object.
    graph: The graph to draw.
- **Line**: 204
- **Reference**: [libs/core/langchain_core/runnables/graph_png.py:204](../libs/core/langchain_core/runnables/graph_png_docs.md)
- **Arguments**: `self`, `viz`, `graph`

### Imports

#### `itertools.groupby`

- **Type**: import
- **Description**: Imported module or function: itertools.groupby

#### `langchain_core.runnables.graph.Graph`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.graph.Graph

#### `langchain_core.runnables.graph.LabelsDict`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.graph.LabelsDict

#### `pygraphviz`

- **Type**: import
- **Description**: Imported module or function: pygraphviz

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

### Identifiers

#### `AGraph`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Adds`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `ContinueLabel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `CustomLabel1`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `CustomLabel2`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Draw`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `EndLabel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Graph`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Helper`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Initializes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `LabelsDict`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Node`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Requires`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Save`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Update`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `Whether`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `__end__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `arial`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `attr`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `bool`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `bytes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `close`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `cluster_`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `cond`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `conditional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `continue`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `current_prefix`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `data`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `directed`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `dotted`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `drawer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `edge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `edges`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `else`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py

#### `entrypoint`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_png.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
