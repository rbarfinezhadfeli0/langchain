# Documentation: test_splitter.xslt

## File Metadata

- **Path**: `libs/text-splitters/tests/test_data/test_splitter.xslt`
- **Type**: .xslt
- **Size**: 274 bytes
- **Lines**: 9

## Original Source

```xslt
<?xml version="1.0"?>
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
    <xsl:template match="node()|@*">
        <xsl:copy>
            <xsl:apply-templates select="node()|@*" />
        </xsl:copy>
    </xsl:template>
</xsl:stylesheet>
```

## Overview

File type: .xslt

## Security & Performance Notes

- No obvious security concerns detected

## Related Files

*To be populated during global analysis phase*

## Testing

This file contains tests.
