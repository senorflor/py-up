# Python 3.13.9 Feature Demonstrations

This project demonstrates all new features introduced in Python 3.13, from version 3.13.0 through patch version 3.13.9.

## Features Demonstrated

- **PEP 703**: Making the Global Interpreter Lock Optional - GIL-free Python (experimental)
- **PEP 649**: Deferred Evaluation of Annotations - Improved annotation handling
- **Experimental JIT Compiler**: Performance improvements for certain workloads
- **Incremental Garbage Collector**: Reduced pause times for better responsiveness
- **Improved REPL**: Syntax highlighting and better error messages
- **Enhanced Subinterpreters**: Better support for multiple interpreters
- **Enhanced Typing Features**: Various typing improvements

## Setup

This project uses `uv` for dependency management and requires Python 3.13.9.

1. Install `uv` if you haven't already:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. The `.tool-versions` file specifies Python 3.13.9 for version managers like `asdf`.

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

## Note on Experimental Features

Some features like GIL-free Python and the JIT compiler require specific build configurations. The standard Python distribution may not include all experimental features enabled.

## Documentation Links

- [What's New in Python 3.13](https://docs.python.org/3.13/whatsnew/3.13.html)
- [PEP 703 - Making the GIL Optional](https://peps.python.org/pep-0703/)
- [PEP 649 - Deferred Evaluation of Annotations](https://peps.python.org/pep-0649/)

