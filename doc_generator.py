#!/usr/bin/env python3
"""Comprehensive documentation generator for repository files."""
import os
import re
import json
import hashlib
from pathlib import Path
from typing import Dict, List, Set, Tuple
from collections import defaultdict
import ast

class DocumentationGenerator:
    """Generate comprehensive documentation for repository files."""

    def __init__(self, repo_root: str, docs_root: str):
        self.repo_root = Path(repo_root)
        self.docs_root = Path(docs_root)
        self.progress_file = self.docs_root / ".progress.log"
        self.processed_files: Set[str] = set()
        self.load_progress()

    def load_progress(self):
        """Load processing progress from log file."""
        if self.progress_file.exists():
            with open(self.progress_file, 'r') as f:
                for line in f:
                    self.processed_files.add(line.strip())

    def save_progress(self, file_path: str):
        """Save progress for a processed file."""
        with open(self.progress_file, 'a') as f:
            f.write(f"{file_path}\n")

    def extract_python_elements(self, content: str, file_path: str) -> Dict:
        """Extract classes, functions, and variables from Python code."""
        elements = {
            "imports": [],
            "classes": [],
            "functions": [],
            "variables": [],
            "docstrings": []
        }

        try:
            tree = ast.parse(content)

            for node in ast.walk(tree):
                # Imports
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        elements["imports"].append(alias.name)
                elif isinstance(node, ast.ImportFrom):
                    module = node.module or ""
                    for alias in node.names:
                        elements["imports"].append(f"{module}.{alias.name}")

                # Classes
                elif isinstance(node, ast.ClassDef):
                    docstring = ast.get_docstring(node) or ""
                    elements["classes"].append({
                        "name": node.name,
                        "docstring": docstring[:500] if docstring else "",
                        "line": node.lineno,
                        "methods": [m.name for m in node.body if isinstance(m, ast.FunctionDef)]
                    })

                # Functions (at module level only, not methods)
                elif isinstance(node, ast.FunctionDef):
                    docstring = ast.get_docstring(node) or ""
                    elements["functions"].append({
                        "name": node.name,
                        "docstring": docstring[:500] if docstring else "",
                        "line": node.lineno,
                        "args": [arg.arg for arg in node.args.args]
                    })

                # Module docstring
                elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
                    if isinstance(node.value.value, str):
                        elements["docstrings"].append(node.value.value[:1000])

        except SyntaxError:
            elements["parse_error"] = "Could not parse Python file"

        return elements

    def extract_keywords(self, content: str, file_path: str) -> List[Dict]:
        """Extract keywords from file content."""
        keywords = {}

        # For Python files, use AST
        if file_path.endswith('.py'):
            elements = self.extract_python_elements(content, file_path)

            # Add imports as keywords
            for imp in set(elements["imports"]):
                keywords[imp] = {
                    "type": "import",
                    "description": f"Imported module or function: {imp}",
                    "file": file_path
                }

            # Add classes
            for cls in elements["classes"]:
                keywords[cls["name"]] = {
                    "type": "class",
                    "description": cls["docstring"][:200] or f"Class definition: {cls['name']}",
                    "line": cls["line"],
                    "methods": cls["methods"],
                    "file": file_path
                }

            # Add functions
            for func in elements["functions"]:
                keywords[func["name"]] = {
                    "type": "function",
                    "description": func["docstring"][:200] or f"Function: {func['name']}",
                    "line": func["line"],
                    "args": func["args"],
                    "file": file_path
                }

        # Extract camelCase and snake_case identifiers
        identifiers = re.findall(r'\b[a-z_][a-z0-9_]{2,}\b|\b[A-Z][a-zA-Z0-9]+\b', content)
        for identifier in set(identifiers):
            if identifier not in keywords and len(identifier) > 3:
                keywords[identifier] = {
                    "type": "identifier",
                    "description": f"Identifier found in {file_path}",
                    "file": file_path
                }

        # Limit to top 200 keywords by frequency
        return sorted(keywords.items(), key=lambda x: x[0])[:200]

    def generate_file_docs(self, file_path: Path) -> Tuple[str, str]:
        """Generate _docs.md and _kw.md for a file."""
        rel_path = file_path.relative_to(self.repo_root)

        # Read file content
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            return self.generate_error_docs(str(rel_path), str(e))

        # Generate documentation
        docs_md = self.create_docs_md(str(rel_path), content, file_path)
        kw_md = self.create_keywords_md(str(rel_path), content, file_path)

        return docs_md, kw_md

    def create_docs_md(self, rel_path: str, content: str, file_path: Path) -> str:
        """Create comprehensive _docs.md file."""
        file_name = file_path.name
        extension = file_path.suffix
        size = len(content)
        lines = content.count('\n') + 1

        # Build documentation
        code_lang = extension[1:] if extension else 'text'
        display_content = content if len(content) < 100000 else content[:100000] + "\n\n... [Content truncated - file is very large]"

        doc = f"""# Documentation: {rel_path}

## File Metadata
- **Path**: `{rel_path}`
- **Type**: {extension or 'no extension'}
- **Size**: {size} bytes ({size / 1024:.2f} KB)
- **Lines**: {lines}
- **Last Modified**: {file_path.stat().st_mtime}

---

## Original Source

```{code_lang}
{display_content}
```

---

## High-Level Overview

"""

        # Add Python-specific overview
        if rel_path.endswith('.py'):
            elements = self.extract_python_elements(content, rel_path)

            if elements.get("docstrings"):
                doc += f"**Module Description:**\n{elements['docstrings'][0]}\n\n"

            doc += f"""**Summary:**
- **Imports**: {len(elements['imports'])} modules/functions imported
- **Classes**: {len(elements['classes'])} class definitions
- **Functions**: {len(elements['functions'])} function definitions

"""

            # Detailed walkthrough
            doc += "---\n\n## Detailed Walkthrough\n\n"

            if elements["classes"]:
                doc += "### Classes\n\n"
                for cls in elements["classes"]:
                    doc += f"""#### `{cls['name']}` (line {cls['line']})\n\n"""
                    if cls['docstring']:
                        doc += f"{cls['docstring']}\n\n"
                    if cls['methods']:
                        doc += f"**Methods**: {', '.join(f'`{m}`' for m in cls['methods'])}\n\n"

            if elements["functions"]:
                doc += "### Functions\n\n"
                for func in elements["functions"]:
                    args_str = ", ".join(func['args'])
                    doc += f"""#### `{func['name']}({args_str})` (line {func['line']})\n\n"""
                    if func['docstring']:
                        doc += f"{func['docstring']}\n\n"

            if elements["imports"]:
                doc += "### Dependencies\n\n"
                doc += "**Imported modules:**\n"
                for imp in sorted(set(elements["imports"]))[:30]:
                    doc += f"- `{imp}`\n"
                doc += "\n"

        else:
            # Generic file overview
            doc += f"This is a `{extension}` file containing {lines} lines of content.\n\n"

        # Add sections for other file types
        doc += """---

## Usage & Examples

"""

        if rel_path.endswith('.py'):
            doc += "Import and use this module in your Python code.\n\n"
        elif rel_path.endswith(('.md', '.txt', '.rst')):
            doc += "This is a documentation or text file. Read directly for information.\n\n"
        elif rel_path.endswith(('.json', '.yaml', '.yml', '.toml')):
            doc += "This is a configuration file. Parse using appropriate libraries.\n\n"

        doc += """---

## Related Files

<!-- Links to related files will be added during index generation -->

---

## Testing & Verification

"""

        if rel_path.endswith('.py') and 'test_' in rel_path:
            doc += "This is a test file. Run using: `pytest " + rel_path + "`\n\n"
        elif rel_path.endswith('.py'):
            test_file = rel_path.replace('.py', '_test.py')
            doc += f"Look for tests in: `{test_file}` or `tests/` directory\n\n"

        doc += """---

## Security & Performance Notes

"""

        # Check for common patterns
        if 'eval(' in content or 'exec(' in content:
            doc += "⚠️ **Security**: Uses `eval()` or `exec()` - review for security implications\n\n"
        if 'TODO' in content or 'FIXME' in content:
            doc += "📝 **Note**: Contains TODO or FIXME comments\n\n"
        if 'deprecated' in content.lower():
            doc += "⚠️ **Warning**: May contain deprecated code or APIs\n\n"

        doc += "---\n\n*Generated by World's Best Repo Book Generator v1.0.0*\n"

        return doc

    def create_keywords_md(self, rel_path: str, content: str, file_path: Path) -> str:
        """Create _kw.md keyword index file."""
        keywords = self.extract_keywords(content, rel_path)

        kw_md = f"""# Keywords: {rel_path}

## Extracted Keywords and Identifiers

This file contains keywords, classes, functions, and important identifiers found in `{rel_path}`.

---

"""

        # Group by type
        by_type = defaultdict(list)
        for kw_name, kw_data in keywords:
            by_type[kw_data["type"]].append((kw_name, kw_data))

        # Write each type
        for kw_type in ["class", "function", "import", "identifier"]:
            if kw_type in by_type:
                kw_md += f"### {kw_type.title()}s\n\n"

                for kw_name, kw_data in sorted(by_type[kw_type])[:50]:  # Limit per type
                    kw_md += f"#### `{kw_name}`\n\n"
                    kw_md += f"- **Type**: {kw_data['type']}\n"
                    kw_md += f"- **Description**: {kw_data['description']}\n"

                    if 'line' in kw_data:
                        kw_md += f"- **Line**: {kw_data['line']}\n"
                        # Link to docs file with anchor
                        docs_file = rel_path.replace(file_path.suffix, f"_docs.md")
                        kw_md += f"- **Reference**: [{rel_path}:{kw_data['line']}](../{docs_file})\n"

                    if 'methods' in kw_data:
                        kw_md += f"- **Methods**: {', '.join(f'`{m}`' for m in kw_data['methods'][:10])}\n"

                    if 'args' in kw_data:
                        kw_md += f"- **Arguments**: {', '.join(f'`{a}`' for a in kw_data['args'])}\n"

                    kw_md += "\n"

        kw_md += "\n---\n\n*Generated by World's Best Repo Book Generator v1.0.0*\n"

        return kw_md

    def generate_error_docs(self, rel_path: str, error: str) -> Tuple[str, str]:
        """Generate error documentation for unreadable files."""
        docs_md = f"""# Documentation: {rel_path}

## Error Reading File

**Error**: {error}

This file could not be read or processed. It may be binary, have encoding issues, or lack permissions.

---

*Generated by World's Best Repo Book Generator v1.0.0*
"""

        kw_md = f"""# Keywords: {rel_path}

No keywords extracted (file read error).

---

*Generated by World's Best Repo Book Generator v1.0.0*
"""

        return docs_md, kw_md

    def process_file(self, file_info: Dict) -> bool:
        """Process a single file and generate documentation."""
        rel_path = file_info["path"]

        # Skip if already processed
        if rel_path in self.processed_files:
            return False

        file_path = self.repo_root / rel_path

        # Generate documentation
        docs_md, kw_md = self.generate_file_docs(file_path)

        # Determine output paths
        out_dir = self.docs_root / Path(rel_path).parent
        out_dir.mkdir(parents=True, exist_ok=True)

        file_base = Path(rel_path).stem + Path(rel_path).suffix.replace('.', '_')
        docs_path = out_dir / f"{file_base}_docs.md"
        kw_path = out_dir / f"{file_base}_kw.md"

        # Write files
        with open(docs_path, 'w', encoding='utf-8') as f:
            f.write(docs_md)

        with open(kw_path, 'w', encoding='utf-8') as f:
            f.write(kw_md)

        # Save progress
        self.save_progress(rel_path)
        self.processed_files.add(rel_path)

        return True

def main():
    """Main entry point."""
    import sys

    repo_root = "/home/user/langchain"
    docs_root = "/home/user/langchain/docs"

    # Load file scan
    with open(f"{docs_root}/file_scan.json", 'r') as f:
        scan_data = json.load(f)

    generator = DocumentationGenerator(repo_root, docs_root)

    # Process text files
    text_files = scan_data["files"]["text"]
    total = len(text_files)
    processed = 0

    print(f"Processing {total} text files...")

    for i, file_info in enumerate(text_files):
        if generator.process_file(file_info):
            processed += 1

        if (i + 1) % 100 == 0:
            print(f"Processed {i + 1}/{total} files ({processed} new)")

    print(f"\nComplete! Processed {processed} new files.")
    print(f"Total files in progress log: {len(generator.processed_files)}")

if __name__ == "__main__":
    main()
