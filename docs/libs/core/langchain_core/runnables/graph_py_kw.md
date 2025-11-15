# Keywords: libs/core/langchain_core/runnables/graph.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/graph.py`.

---

### Classs

#### `Branch`

- **Type**: class
- **Description**: Branch in a graph.
- **Line**: 128
- **Reference**: [libs/core/langchain_core/runnables/graph.py:128](../libs/core/langchain_core/runnables/graph_docs.md)
- **Methods**: 

#### `CurveStyle`

- **Type**: class
- **Description**: Enum for different curve styles supported by Mermaid.
- **Line**: 137
- **Reference**: [libs/core/langchain_core/runnables/graph.py:137](../libs/core/langchain_core/runnables/graph_docs.md)
- **Methods**: 

#### `Edge`

- **Type**: class
- **Description**: Edge in a graph.
- **Line**: 63
- **Reference**: [libs/core/langchain_core/runnables/graph.py:63](../libs/core/langchain_core/runnables/graph_docs.md)
- **Methods**: `copy`

#### `Graph`

- **Type**: class
- **Description**: Graph of nodes and edges.

Args:
    nodes: Dictionary of nodes in the graph. Defaults to an empty dictionary.
    edges: List of edges in the graph. Defaults to an empty list.
- **Line**: 253
- **Reference**: [libs/core/langchain_core/runnables/graph.py:253](../libs/core/langchain_core/runnables/graph_docs.md)
- **Methods**: `to_json`, `__bool__`, `next_id`, `add_node`, `remove_node`, `add_edge`, `extend`, `reid`, `first_node`, `last_node`

#### `LabelsDict`

- **Type**: class
- **Description**: Dictionary of labels for nodes and edges in a graph.
- **Line**: 38
- **Reference**: [libs/core/langchain_core/runnables/graph.py:38](../libs/core/langchain_core/runnables/graph_docs.md)
- **Methods**: 

#### `MermaidDrawMethod`

- **Type**: class
- **Description**: Enum for different draw methods supported by Mermaid.
- **Line**: 169
- **Reference**: [libs/core/langchain_core/runnables/graph.py:169](../libs/core/langchain_core/runnables/graph_docs.md)
- **Methods**: 

#### `Node`

- **Type**: class
- **Description**: Node in a graph.
- **Line**: 93
- **Reference**: [libs/core/langchain_core/runnables/graph.py:93](../libs/core/langchain_core/runnables/graph_docs.md)
- **Methods**: `copy`

#### `NodeStyles`

- **Type**: class
- **Description**: Schema for Hexadecimal color codes for different node types.

Args:
    default: The default color code.
    first: The color code for the first node.
    last: The color code for the last node.
- **Line**: 155
- **Reference**: [libs/core/langchain_core/runnables/graph.py:155](../libs/core/langchain_core/runnables/graph_docs.md)
- **Methods**: 

#### `Stringifiable`

- **Type**: class
- **Description**: Protocol for objects that can be converted to a string.
- **Line**: 31
- **Reference**: [libs/core/langchain_core/runnables/graph.py:31](../libs/core/langchain_core/runnables/graph_docs.md)
- **Methods**: `__str__`

### Functions

#### `__bool__`

- **Type**: function
- **Description**: Return whether the graph has any nodes.
- **Line**: 301
- **Reference**: [libs/core/langchain_core/runnables/graph.py:301](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `self`

#### `__str__`

- **Type**: function
- **Description**: Convert the object to a string.
- **Line**: 34
- **Reference**: [libs/core/langchain_core/runnables/graph.py:34](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `self`

#### `_first_node`

- **Type**: function
- **Description**: Find the single node that is not a target of any edge.

Exclude nodes/sources with IDs in the exclude list.

If there is no such node, or there are multiple, return `None`.

When drawing the graph, th
- **Line**: 705
- **Reference**: [libs/core/langchain_core/runnables/graph.py:705](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `graph`, `exclude`

#### `_get_node_id`

- **Type**: function
- **Description**: Function: _get_node_id
- **Line**: 437
- **Reference**: [libs/core/langchain_core/runnables/graph.py:437](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `node_id`

#### `_last_node`

- **Type**: function
- **Description**: Find the single node that is not a source of any edge.

Exclude nodes/targets with IDs in the exclude list.

If there is no such node, or there are multiple, return `None`.

When drawing the graph, th
- **Line**: 723
- **Reference**: [libs/core/langchain_core/runnables/graph.py:723](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `graph`, `exclude`

#### `add_edge`

- **Type**: function
- **Description**: Add an edge to the graph and return it.

Args:
    source: The source node of the edge.
    target: The target node of the edge.
    data: Optional data associated with the edge.
    conditional: Whet
- **Line**: 351
- **Reference**: [libs/core/langchain_core/runnables/graph.py:351](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `self`, `source`, `target`, `data`, `conditional`

#### `add_node`

- **Type**: function
- **Description**: Add a node to the graph and return it.

Args:
    data: The data of the node.
    id: The id of the node.
    metadata: Optional metadata for the node.

Returns:
    The node that was added to the gra
- **Line**: 312
- **Reference**: [libs/core/langchain_core/runnables/graph.py:312](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `self`, `data`, `id`

#### `copy`

- **Type**: function
- **Description**: Return a copy of the node with optional new id and name.

Args:
    id: The new node id.
    name: The new node name.

Returns:
    A copy of the node with the new id and name.
- **Line**: 105
- **Reference**: [libs/core/langchain_core/runnables/graph.py:105](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `self`

#### `draw_ascii`

- **Type**: function
- **Description**: Draw the graph as an ASCII art string.

Returns:
    The ASCII art string.
- **Line**: 507
- **Reference**: [libs/core/langchain_core/runnables/graph.py:507](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `self`

#### `draw_mermaid`

- **Type**: function
- **Description**: Draw the graph as a Mermaid syntax string.

Args:
    with_styles: Whether to include styles in the syntax.
    curve_style: The style of the edges.
    node_colors: The colors of the nodes.
    wrap_
- **Line**: 575
- **Reference**: [libs/core/langchain_core/runnables/graph.py:575](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `self`

#### `draw_mermaid_png`

- **Type**: function
- **Description**: Draw the graph as a PNG image using Mermaid.

Args:
    curve_style: The style of the edges.
    node_colors: The colors of the nodes.
    wrap_label_n_words: The number of words to wrap the node labe
- **Line**: 630
- **Reference**: [libs/core/langchain_core/runnables/graph.py:630](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `self`

#### `draw_png`

- **Type**: function
- **Description**: Draw the graph as a PNG image.

Args:
    output_file_path: The path to save the image to. If `None`, the image
        is not saved.
    fontname: The name of the font to use.
    labels: Optional la
- **Line**: 541
- **Reference**: [libs/core/langchain_core/runnables/graph.py:541](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `self`, `output_file_path`, `fontname`, `labels`

#### `extend`

- **Type**: function
- **Description**: Add all nodes and edges from another graph.

Note this doesn't check for duplicates, nor does it connect the graphs.

Args:
    graph: The graph to add.
    prefix: The prefix to add to the node ids.

- **Line**: 384
- **Reference**: [libs/core/langchain_core/runnables/graph.py:384](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `self`, `graph`

#### `first_node`

- **Type**: function
- **Description**: Find the single node that is not a target of any edge.

If there is no such node, or there are multiple, return `None`.
When drawing the graph, this node would be the origin.

Returns:
    The first n
- **Line**: 457
- **Reference**: [libs/core/langchain_core/runnables/graph.py:457](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `self`

#### `is_uuid`

- **Type**: function
- **Description**: Check if a string is a valid UUID.

Args:
    value: The string to check.

Returns:
    `True` if the string is a valid UUID, `False` otherwise.
- **Line**: 47
- **Reference**: [libs/core/langchain_core/runnables/graph.py:47](../libs/core/langchain_core/runnables/graph_docs.md)
- **Arguments**: `value`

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

#### `collections.defaultdict`

- **Type**: import
- **Description**: Imported module or function: collections.defaultdict

#### `dataclasses.dataclass`

- **Type**: import
- **Description**: Imported module or function: dataclasses.dataclass

#### `dataclasses.field`

- **Type**: import
- **Description**: Imported module or function: dataclasses.field

#### `enum.Enum`

- **Type**: import
- **Description**: Imported module or function: enum.Enum

#### `inspect`

- **Type**: import
- **Description**: Imported module or function: inspect

### Identifiers

#### `ASCII`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `BASIS`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `BaseModel`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `CARDINAL`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Callable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Check`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Convert`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Defaults`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Dictionary`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Draw`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Enum`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Exclude`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `FBT001`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `FBT002`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Find`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Hexadecimal`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Import`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `JSON`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `LINEAR`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Labels`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `List`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Mermaid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `NATURAL`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `NamedTuple`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Note`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Optional`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `PLC0415`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `PYPPETEER`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `PngDrawer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Print`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Protocol`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Pydantic`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Pyppeteer`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Remove`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Return`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Runnable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `RunnableSerializable`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `RunnableType`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Runnables`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `STEP`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Schema`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `Source`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py

#### `T201`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
