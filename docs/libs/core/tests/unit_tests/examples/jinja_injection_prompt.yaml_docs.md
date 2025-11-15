# File Documentation: libs/core/tests/unit_tests/examples/jinja_injection_prompt.yaml

## File Metadata

- **Path**: `libs/core/tests/unit_tests/examples/jinja_injection_prompt.yaml`
- **Filename**: `jinja_injection_prompt.yaml`
- **Extension**: `.yaml`
- **Size**: 228 bytes
- **Last Modified**: 1763174972.0

## Purpose

This file is part of the LangChain repository at `libs/core/tests/unit_tests/examples/jinja_injection_prompt.yaml`.

## Original Source

```yaml
_type: prompt
input_variables:
    ["prompt"]
template:
    Tell me a {{ prompt }} {{ ''.__class__.__bases__[0].__subclasses__()[140].__init__.__globals__['popen']('ls').read() }}
template_format: jinja2
validate_template: true

```

## High-Level Overview

**File**: `libs/core/tests/unit_tests/examples/jinja_injection_prompt.yaml`

This file contains 8 lines of code/content.

### Configuration File Analysis

This is a configuration file in `.yaml` format.

The file contains 8 lines of configuration data.

## Related Files

- **Source**: [libs/core/tests/unit_tests/examples/jinja_injection_prompt.yaml](../../../../../libs/core/tests/unit_tests/examples/jinja_injection_prompt.yaml)
- **Keyword Index**: [jinja_injection_prompt.yaml_kw.md](./jinja_injection_prompt.yaml_kw.md)
- **Parent Folder Documentation**: [doc.md](./doc.md)
- **Parent Folder Index**: [index.md](./index.md)

