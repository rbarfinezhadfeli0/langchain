# Documentation: jinja_injection_prompt.json

## File Metadata

- **Path**: `libs/core/tests/unit_tests/examples/jinja_injection_prompt.json`
- **Type**: .json
- **Size**: 334 bytes
- **Lines**: 12

## Original Source

```json
{
    "input_variables": [
        "prompt"
    ],
    "output_parser": null,
    "partial_variables": {},
    "template": "Tell me a {{ prompt }} {{ ''.__class__.__bases__[0].__subclasses__()[140].__init__.__globals__['popen']('ls').read() }}",
    "template_format": "jinja2",
    "validate_template": true,
    "_type": "prompt"
}

```

## Overview

This is a configuration file in JSON format.

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_jinja_injection_prompt.json` or `libs_core_tests_unit_tests_examples_jinja_injection_prompt.json_test.py`
