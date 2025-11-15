#!/usr/bin/env python3
"""Repository scanner for documentation generation."""
import os
import json
import hashlib
import mimetypes
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any

# Repository root
REPO_ROOT = Path("/home/user/langchain")
DOCS_ROOT = REPO_ROOT / "docs"

# Ignore patterns
IGNORE_PATTERNS = {
    ".git", "__pycache__", ".pytest_cache", ".mypy_cache",
    "node_modules", ".venv", "venv", ".egg-info", "dist", "build",
    "docs"  # Don't scan our own output
}

# Binary extensions
BINARY_EXTENSIONS = {
    '.png', '.jpg', '.jpeg', '.gif', '.ico', '.pdf', '.zip', '.tar', '.gz',
    '.whl', '.pyc', '.so', '.dylib', '.dll', '.exe', '.bin', '.dat',
    '.pkl', '.pickle', '.npy', '.npz', '.h5', '.hdf5', '.db', '.sqlite'
}

def should_ignore(path: Path) -> bool:
    """Check if path should be ignored."""
    parts = path.parts
    return any(pattern in parts for pattern in IGNORE_PATTERNS)

def is_likely_binary(path: Path) -> bool:
    """Check if file is likely binary."""
    return path.suffix.lower() in BINARY_EXTENSIONS

def get_file_hash(path: Path) -> str:
    """Get SHA256 hash of file."""
    try:
        hasher = hashlib.sha256()
        with open(path, 'rb') as f:
            for chunk in iter(lambda: f.read(8192), b''):
                hasher.update(chunk)
        return hasher.hexdigest()
    except Exception:
        return "error"

def scan_repository() -> Dict[str, Any]:
    """Scan the repository and create file inventory."""
    files = []
    total_size = 0
    text_files = []
    binary_files = []
    large_files = []

    for root, dirs, filenames in os.walk(REPO_ROOT):
        root_path = Path(root)

        # Filter out ignored directories
        dirs[:] = [d for d in dirs if not should_ignore(root_path / d)]

        for filename in filenames:
            file_path = root_path / filename

            if should_ignore(file_path):
                continue

            try:
                stat = file_path.stat()
                size = stat.st_size
                total_size += size

                rel_path = file_path.relative_to(REPO_ROOT)

                file_info = {
                    "path": str(rel_path),
                    "size": size,
                    "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                    "is_binary": is_likely_binary(file_path),
                    "hash": get_file_hash(file_path) if size < 10 * 1024 * 1024 else "skipped-large"
                }

                files.append(file_info)

                # Classify
                if size > 100 * 1024 * 1024:  # >100MB
                    large_files.append(str(rel_path))
                elif is_likely_binary(file_path):
                    binary_files.append(str(rel_path))
                else:
                    text_files.append(str(rel_path))

            except Exception as e:
                print(f"Error processing {file_path}: {e}")
                continue

    return {
        "files": files,
        "total_files": len(files),
        "total_size": total_size,
        "text_files": text_files,
        "binary_files": binary_files,
        "large_files": large_files
    }

if __name__ == "__main__":
    print("Scanning repository...")
    inventory = scan_repository()

    # Save inventory
    output_path = DOCS_ROOT / "file_inventory.json"
    with open(output_path, 'w') as f:
        json.dump(inventory, f, indent=2)

    print(f"Scanned {inventory['total_files']} files")
    print(f"Text files: {len(inventory['text_files'])}")
    print(f"Binary files: {len(inventory['binary_files'])}")
    print(f"Large files: {len(inventory['large_files'])}")
    print(f"Total size: {inventory['total_size'] / 1024 / 1024:.2f} MB")
    print(f"Inventory saved to {output_path}")
