# Keywords: libs/core/langchain_core/runnables/graph_ascii.py

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `libs/core/langchain_core/runnables/graph_ascii.py`.

---

### Classs

#### `AsciiCanvas`

- **Type**: class
- **Description**: Class for drawing in ASCII.
- **Line**: 57
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:57](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Methods**: `__init__`, `draw`, `point`, `line`, `text`, `box`

#### `VertexViewer`

- **Type**: class
- **Description**: VertexViewer class.

Class to define vertex box boundaries that will be accounted for during
graph building by grandalf.
- **Line**: 27
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:27](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Methods**: `__init__`, `h`, `w`

#### `_EdgeViewer`

- **Type**: class
- **Description**: Class definition: _EdgeViewer
- **Line**: 190
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:190](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Methods**: `__init__`, `setpath`

### Functions

#### `__init__`

- **Type**: function
- **Description**: Function: __init__
- **Line**: 191
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:191](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Arguments**: `self`

#### `_build_sugiyama_layout`

- **Type**: function
- **Description**: Function: _build_sugiyama_layout
- **Line**: 198
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:198](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Arguments**: `vertices`, `edges`

#### `box`

- **Type**: function
- **Description**: Create a box on ASCII canvas.

Args:
    x0: x coordinate of the box corner.
    y0: y coordinate of the box corner.
    width: box width.
    height: box height.
- **Line**: 160
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:160](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Arguments**: `self`, `x0`, `y0`, `width`, `height`

#### `draw`

- **Type**: function
- **Description**: Draws ASCII canvas on the screen.

Returns:
    The ASCII canvas string.
- **Line**: 81
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:81](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Arguments**: `self`

#### `draw_ascii`

- **Type**: function
- **Description**: Build a DAG and draw it in ASCII.

Args:
    vertices: list of graph vertices.
    edges: list of graph edges.

Raises:
    ValueError: if the canvas dimensions are invalid or if
        edge coordina
- **Line**: 244
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:244](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Arguments**: `vertices`, `edges`

#### `h`

- **Type**: function
- **Description**: Height of the box.
- **Line**: 47
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:47](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Arguments**: `self`

#### `line`

- **Type**: function
- **Description**: Create a line on ASCII canvas.

Args:
    x0: x coordinate where the line should start.
    y0: y coordinate where the line should start.
    x1: x coordinate where the line should end.
    y1: y coor
- **Line**: 117
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:117](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Arguments**: `self`, `x0`, `y0`, `x1`, `y1`, `char`

#### `point`

- **Type**: function
- **Description**: Create a point on ASCII canvas.

Args:
    x: x coordinate. Should be `>= 0` and `<` number of columns in
        the canvas.
    y: y coordinate. Should be `>= 0` an `<` number of lines in the
      
- **Line**: 90
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:90](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Arguments**: `self`, `x`, `y`, `char`

#### `setpath`

- **Type**: function
- **Description**: Function: setpath
- **Line**: 194
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:194](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Arguments**: `self`, `pts`

#### `text`

- **Type**: function
- **Description**: Print a text on ASCII canvas.

Args:
    x: x coordinate where the text should start.
    y: y coordinate where the text should start.
    text: string that should be printed.
- **Line**: 149
- **Reference**: [libs/core/langchain_core/runnables/graph_ascii.py:149](../libs/core/langchain_core/runnables/graph_ascii_docs.md)
- **Arguments**: `self`, `x`, `y`, `text`

### Imports

#### `__future__.annotations`

- **Type**: import
- **Description**: Imported module or function: __future__.annotations

#### `collections.abc.Mapping`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Mapping

#### `collections.abc.Sequence`

- **Type**: import
- **Description**: Imported module or function: collections.abc.Sequence

#### `grandalf.graphs.Edge`

- **Type**: import
- **Description**: Imported module or function: grandalf.graphs.Edge

#### `grandalf.graphs.Graph`

- **Type**: import
- **Description**: Imported module or function: grandalf.graphs.Graph

#### `grandalf.graphs.Vertex`

- **Type**: import
- **Description**: Imported module or function: grandalf.graphs.Vertex

#### `grandalf.layouts.SugiyamaLayout`

- **Type**: import
- **Description**: Imported module or function: grandalf.layouts.SugiyamaLayout

#### `grandalf.routing.route_with_lines`

- **Type**: import
- **Description**: Imported module or function: grandalf.routing.route_with_lines

#### `langchain_core.runnables.graph.Edge`

- **Type**: import
- **Description**: Imported module or function: langchain_core.runnables.graph.Edge

#### `math`

- **Type**: import
- **Description**: Imported module or function: math

#### `os`

- **Type**: import
- **Description**: Imported module or function: os

#### `typing.Any`

- **Type**: import
- **Description**: Imported module or function: typing.Any

#### `typing.TYPE_CHECKING`

- **Type**: import
- **Description**: Imported module or function: typing.TYPE_CHECKING

### Identifiers

#### `ASCII`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Adapted`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Args`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Build`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Canvas`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Class`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Create`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Draws`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Edge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Example`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `False`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Graph`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `HEIGHT`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Height`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `ImportError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Install`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Invalid`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Just`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `LangEdge`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Mapping`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `NOTE`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `None`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Print`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Raises`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Returns`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Sequence`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Should`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `SugiyamaLayout`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `TIMEOUT`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `True`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `ValueError`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Vertex`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `Width`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `__future__`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `about`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `accounted`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `actually`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `annotations`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `append`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `before`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `best`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `blob`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `bottom`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `boundaries`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `bounds`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `boxes`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `building`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `canvas`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `canvas_cols`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py

#### `canvas_lines`

- **Type**: identifier
- **Description**: Identifier found in libs/core/langchain_core/runnables/graph_ascii.py


---

*Generated by World's Best Repo Book Generator v1.0.0*
