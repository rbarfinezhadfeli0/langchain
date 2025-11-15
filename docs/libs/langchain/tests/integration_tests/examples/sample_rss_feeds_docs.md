# Documentation: sample_rss_feeds.opml

## File Metadata

- **Path**: `libs/langchain/tests/integration_tests/examples/sample_rss_feeds.opml`
- **Type**: .opml
- **Size**: 571 bytes
- **Lines**: 14

## Original Source

```opml
<?xml version="1.0" encoding="UTF-8"?>

<opml version="1.0">
    <head>
        <title>Sample RSS feed subscriptions</title>
    </head>
    <body>
        <outline text="Tech" title="Tech">
            <outline type="rss" text="Engadget" title="Engadget" xmlUrl="http://www.engadget.com/rss-full.xml" htmlUrl="http://www.engadget.com"/>
            <outline type="rss" text="Ars Technica - All content" title="Ars Technica - All content" xmlUrl="http://feeds.arstechnica.com/arstechnica/index/" htmlUrl="https://arstechnica.com"/>
        </outline>
    </body>
</opml>

```

## Overview

File type: .opml

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

Look for tests in `tests/` directories matching `test_sample_rss_feeds.opml` or `libs_langchain_tests_integration_tests_examples_sample_rss_feeds.opml_test.py`
