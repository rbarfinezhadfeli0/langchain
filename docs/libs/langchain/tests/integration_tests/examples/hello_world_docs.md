# Documentation: hello_world.js

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/examples/hello_world.js`
- **Type**: .js
- **Size**: 157 bytes
- **Lines**: 13

## Original Source

```js
class HelloWorld {
  sayHello() {
    console.log("Hello World!");
  }
}

function main() {
  const hello = new HelloWorld();
  hello.sayHello();
}

main();

```

## Overview

File type: .js

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_hello_world.js` or `libs_langchain_tests_integration_tests_examples_hello_world.js_test.py`
