# Documentation: few_shot_prompt_yaml_examples.yaml

## File Metadata

- **Path**: `libs/core/tests/unit_tests/examples/few_shot_prompt_yaml_examples.yaml`
- **Type**: .yaml
- **Size**: 314 bytes
- **Lines**: 16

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
    examples.yaml
suffix:
    "Input: {adjective}\nOutput:"

```

## Overview

This is a configuration file in YAML format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_few_shot_prompt_yaml_examples.yaml` or `libs_core_tests_unit_tests_examples_few_shot_prompt_yaml_examples.yaml_test.py`
