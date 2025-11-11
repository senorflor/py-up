# Python 3.14.0 Feature Demonstrations

This project demonstrates all new features introduced in Python 3.14.0, released October 7, 2025.

## Features Demonstrated

- **PEP 779**: Free-Threaded Python Support - Official GIL-free support
- **PEP 649**: Deferred Evaluation of Annotations - Now default (no future import needed)
- **PEP 750**: Template String Literals (t-strings) - Custom string processing
- **PEP 734**: Multiple Interpreters in Standard Library - Sub-interpreter support
- **PEP 784**: Zstandard Compression Module - compression.zstd module
- **PEP 758**: Simplified Exception Handling - except/except* without brackets
- **PEP 768**: Zero-Overhead External Debugger Interface
- **UUID Versions 6-8**: Enhanced uuid module with new versions
- **PEP 765**: Control Flow Restrictions in finally Blocks
- **PEP 741**: Improved C API Configuration
- **Syntax Highlighting in REPL**: Enhanced interactive interpreter
- **Experimental JIT Compiler**: Included in official binaries

## Setup

This project uses `uv` for dependency management and requires Python 3.14.0.

1. Install `uv` if you haven't already:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. The `.tool-versions` file specifies Python 3.14.0 for version managers like `asdf`.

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

## Documentation Links

- [What's New in Python 3.14](https://docs.python.org/3.14/whatsnew/3.14.html)
- [PEP 779 - Free-Threaded Python](https://peps.python.org/pep-0779/)
- [PEP 649 - Deferred Evaluation of Annotations](https://peps.python.org/pep-0649/)
- [PEP 750 - Template String Literals](https://peps.python.org/pep-0750/)
- [PEP 734 - Multiple Interpreters](https://peps.python.org/pep-0734/)
- [PEP 784 - Zstandard Compression](https://peps.python.org/pep-0784/)
- [PEP 758 - Simplified Exception Handling](https://peps.python.org/pep-0758/)
- [PEP 768 - Zero-Overhead Debugger Interface](https://peps.python.org/pep-0768/)
- [PEP 765 - Control Flow Restrictions](https://peps.python.org/pep-0765/)
- [PEP 741 - Improved C API](https://peps.python.org/pep-0741/)

