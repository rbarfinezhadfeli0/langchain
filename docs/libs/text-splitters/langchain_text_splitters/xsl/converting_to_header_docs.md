# Documentation: converting_to_header.xslt

## File Metadata

- **Path**: `libs/text-splitters/langchain_text_splitters/xsl/converting_to_header.xslt`
- **Type**: .xslt
- **Size**: 1073 bytes
- **Lines**: 29

## Original Source

```xslt
<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <!-- Copy all nodes and attributes by default -->
  <xsl:template match="@*|node()">
    <xsl:copy>
      <xsl:apply-templates select="@*|node()"/>
    </xsl:copy>
  </xsl:template>

  <!-- Match any element that has a font-size attribute larger than 20px -->
  <xsl:template match="*[@style[contains(., 'font-size')]]">
    <!-- Extract the font size value from the style attribute -->
    <xsl:variable name="font-size" select="substring-before(substring-after(@style, 'font-size:'), 'px')" />
    <!-- Check if the font size is larger than 20 -->
    <xsl:choose>
      <xsl:when test="$font-size > 20">
        <!-- Replace the element with a header tag -->
        <h1>
          <xsl:apply-templates select="@*|node()"/>
        </h1>
      </xsl:when>
      <xsl:otherwise>
        <!-- Keep the original element -->
        <xsl:copy>
          <xsl:apply-templates select="@*|node()"/>
        </xsl:copy>
      </xsl:otherwise>
    </xsl:choose>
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

Look for tests in `tests/` directories matching `test_converting_to_header.xslt` or `libs_text-splitters_langchain_text_splitters_xsl_converting_to_header.xslt_test.py`
