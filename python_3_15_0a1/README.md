# Python 3.15.0a1 (Prerelease) Feature Demonstrations

This project demonstrates new features introduced in Python 3.15.0a1 (alpha 1), released October 14, 2025.

**⚠️ WARNING: Python 3.15 is prerelease. Features may change before the final release.**

## Features Demonstrated

- **PEP 686**: UTF-8 as Default Encoding - UTF-8 is now the default for file operations
- **PEP 799**: Dedicated Profiling Package - High-frequency sampling profiler with minimal overhead
- **PEP 782**: PyBytesWriter C API - Efficient bytes object creation for C extensions
- **Improved Error Messages**: Suggests correct attribute names on AttributeError

## Setup

This project uses `uv` for dependency management and requires Python 3.15.0a1 (alpha 1).

1. Install `uv` if you haven't already:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. The `.tool-versions` file specifies Python 3.15.0a1 for version managers like `asdf`.

3. Create and activate the virtual environment:
   ```bash
   uv venv
   source .venv/bin/activate  # On Unix/MacOS
   # or
   .venv\Scripts\activate     # On Windows
   ```

4. Run the demonstration:
   ```bash
   python demo_features.py
   ```

## Prerelease Notice

Python 3.15 is currently in alpha phase. The features demonstrated here are based on the alpha 1 release and may change before the final release. Always refer to the official Python documentation for the most up-to-date information.

## Documentation Links

- [What's New in Python 3.15](https://docs.python.org/3.15/whatsnew/3.15.html)
- [PEP 686 - UTF-8 as Default Encoding](https://peps.python.org/pep-0686/)
- [PEP 799 - Dedicated Profiling Package](https://peps.python.org/pep-0799/)
- [PEP 782 - PyBytesWriter C API](https://peps.python.org/pep-0782/)
- [Python 3.15.0a1 Release Notes](https://blog.python.org/2025/10/python-3150-alpha-1.html)

