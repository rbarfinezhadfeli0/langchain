# Documentation: test_return_direct_graph.ambr

## File Metadata

- **Path**: `libs/langchain_v1/tests/unit_tests/agents/__snapshots__/test_return_direct_graph.ambr`
- **Type**: .ambr
- **Size**: 1414 bytes
- **Lines**: 70

## Original Source

```ambr
# serializer version: 1
# name: test_agent_graph_with_mixed_tools
  '''
  ---
  config:
    flowchart:
      curve: linear
  ---
  graph TD;
  	__start__([<p>__start__</p>]):::first
  	model(model)
  	tools(tools)
  	__end__([<p>__end__</p>]):::last
  	__start__ --> model;
  	model -.-> __end__;
  	model -.-> tools;
  	tools -.-> __end__;
  	tools -.-> model;
  	classDef default fill:#f2f0ff,line-height:1.2
  	classDef first fill-opacity:0
  	classDef last fill:#bfb6fc
  
  '''
# ---
# name: test_agent_graph_with_return_direct_tool
  '''
  ---
  config:
    flowchart:
      curve: linear
  ---
  graph TD;
  	__start__([<p>__start__</p>]):::first
  	model(model)
  	tools(tools)
  	__end__([<p>__end__</p>]):::last
  	__start__ --> model;
  	model -.-> __end__;
  	model -.-> tools;
  	tools -.-> __end__;
  	tools -.-> model;
  	classDef default fill:#f2f0ff,line-height:1.2
  	classDef first fill-opacity:0
  	classDef last fill:#bfb6fc
  
  '''
# ---
# name: test_agent_graph_without_return_direct_tools
  '''
  ---
  config:
    flowchart:
      curve: linear
  ---
  graph TD;
  	__start__([<p>__start__</p>]):::first
  	model(model)
  	tools(tools)
  	__end__([<p>__end__</p>]):::last
  	__start__ --> model;
  	model -.-> __end__;
  	model -.-> tools;
  	tools -.-> model;
  	classDef default fill:#f2f0ff,line-height:1.2
  	classDef first fill-opacity:0
  	classDef last fill:#bfb6fc
  
  '''
# ---

```

## Overview

File type: .ambr

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
