# File Documentation: libs/core/tests/unit_tests/examples/few_shot_prompt.yaml

## File Metadata

- **Path**: `libs/core/tests/unit_tests/examples/few_shot_prompt.yaml`
- **Filename**: `few_shot_prompt.yaml`
- **Extension**: `.yaml`
- **Size**: 314 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/examples/few_shot_prompt.yaml`.

## Original Source

```yaml
_type: few_shot
input_variables:
    ["adjective"]
prefix: 
    Write antonyms for the following words.
example_prompt:
    _type: prompt
    input_variables:
        ["input", "output"]
    template:
        "Input: {input}\nOutput: {output}"
examples:
    examples.json
suffix:
    "Input: {adjective}\nOutput:"

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/examples/few_shot_prompt.yaml`

This file contains 16 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.yaml` format.

The file contains 16 lines of configuration data.

## Related Files

- **Source**: [libs/core/tests/unit_tests/examples/few_shot_prompt.yaml](../../../../../libs/core/tests/unit_tests/examples/few_shot_prompt.yaml)
- **Keyword Index**: [few_shot_prompt.yaml_kw.md](./few_shot_prompt.yaml_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

