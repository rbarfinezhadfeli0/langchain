# Documentation: simple_prompt.yaml

## File Metadata

- **Path**: `libs/core/tests/unit_tests/examples/simple_prompt.yaml`
- **Type**: .yaml
- **Size**: 145 bytes
- **Lines**: 8

## Original Source

```yaml
_type: prompt
input_variables:
    ["adjective"]
partial_variables:
    content: dogs
template: 
    Tell me a {adjective} joke about {content}.

```

## Overview

This is a configuration file in YAML format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_simple_prompt.yaml` or `libs_core_tests_unit_tests_examples_simple_prompt.yaml_test.py`
