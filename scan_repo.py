#!/usr/bin/env python3
"""Repository scanner for documentation generation."""
import os
import json
import hashlib
import mimetypes
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple

# Binary/media extensions to skip content analysis
BINARY_EXTENSIONS = {
    '.png', '.jpg', '.jpeg', '.gif', '.bmp', '.ico', '.svg',
    '.pdf', '.zip', '.tar', '.gz', '.bz2', '.xz', '.7z',
    '.exe', '.dll', '.so', '.dylib', '.a', '.o',
    '.whl', '.egg', '.pyc', '.pyo', '.class',
    '.ttf', '.woff', '.woff2', '.eot',
    '.mp3', '.mp4', '.avi', '.mov', '.wav',
    '.db', '.sqlite', '.lock'
}

# Large file threshold (10MB)
LARGE_FILE_THRESHOLD = 10 * 1024 * 1024

def get_file_category(file_path: Path) -> str:
    """Categorize file as text, binary, or large."""
    try:
        size = file_path.stat().st_size
        suffix = file_path.suffix.lower()

        if suffix in BINARY_EXTENSIONS:
            return "binary"

        if size > LARGE_FILE_THRESHOLD:
            return "large"

        # Try to read as text
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                f.read(1024)  # Read first 1KB
            return "text"
        except (UnicodeDecodeError, PermissionError):
            return "binary"
    except Exception:
        return "error"

def scan_repository(root_path: str) -> Dict:
    """Scan repository and classify all files."""
    root = Path(root_path)

    files_by_category = {
        "text": [],
        "binary": [],
        "large": [],
        "error": []
    }

    total_size = 0
    file_count = 0

    # Skip patterns
    skip_patterns = {'.git', '__pycache__', 'node_modules', '.pytest_cache',
                    '.mypy_cache', '.tox', 'venv', '.venv', 'docs'}

    for item in root.rglob('*'):
        # Skip if any parent matches skip patterns
        if any(part in skip_patterns for part in item.parts):
            continue

        if item.is_file():
            file_count += 1
            try:
                size = item.stat().st_size
                total_size += size
                rel_path = str(item.relative_to(root))

                category = get_file_category(item)

                file_info = {
                    "path": rel_path,
                    "size": size,
                    "extension": item.suffix,
                    "modified": item.stat().st_mtime
                }

                files_by_category[category].append(file_info)

            except Exception as e:
                files_by_category["error"].append({
                    "path": str(item.relative_to(root)),
                    "error": str(e)
                })

    return {
        "scan_time": datetime.utcnow().isoformat(),
        "root_path": root_path,
        "total_files": file_count,
        "total_size": total_size,
        "categories": {
            "text": len(files_by_category["text"]),
            "binary": len(files_by_category["binary"]),
            "large": len(files_by_category["large"]),
            "error": len(files_by_category["error"])
        },
        "files": files_by_category
    }

if __name__ == "__main__":
    result = scan_repository("/home/user/langchain")

    # Save scan results
    with open("/home/user/langchain/docs/file_scan.json", "w") as f:
        json.dump(result, f, indent=2)

    # Print summary
    print(f"Scan complete:")
    print(f"  Total files: {result['total_files']}")
    print(f"  Total size: {result['total_size'] / (1024*1024):.2f} MB")
    print(f"  Text files: {result['categories']['text']}")
    print(f"  Binary files: {result['categories']['binary']}")
    print(f"  Large files: {result['categories']['large']}")
    print(f"  Errors: {result['categories']['error']}")
