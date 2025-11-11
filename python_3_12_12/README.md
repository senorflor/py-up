# Python 3.12.12 Feature Demonstrations

This project demonstrates all new features introduced in Python 3.12, from version 3.12.0 through patch version 3.12.12.

## Features Demonstrated

- **PEP 695**: Type Parameter Syntax - new syntax for generic classes and functions
- **PEP 701**: Syntactic Formalization of f-strings - improved f-string capabilities
- **PEP 698**: Override Decorator - ensures methods actually override base class methods
- **PEP 688**: Making the Buffer Protocol Accessible in Python
- **PEP 684**: A Per-Interpreter GIL - allows parallelism between interpreters
- **PEP 692**: Using TypedDict for more precise **kwargs typing

## Setup

This project uses `uv` for dependency management and requires Python 3.12.12.

1. Install `uv` if you haven't already:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. The `.tool-versions` file specifies Python 3.12.12 for version managers like `asdf`.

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

- [What's New in Python 3.12](https://docs.python.org/3.12/whatsnew/3.12.html)
- [PEP 695 - Type Parameter Syntax](https://peps.python.org/pep-0695/)
- [PEP 701 - Syntactic Formalization of f-strings](https://peps.python.org/pep-0701/)
- [PEP 698 - Override Decorator](https://peps.python.org/pep-0698/)
- [PEP 688 - Buffer Protocol](https://peps.python.org/pep-0688/)
- [PEP 684 - Per-Interpreter GIL](https://peps.python.org/pep-0684/)
- [PEP 692 - TypedDict for kwargs](https://peps.python.org/pep-0692/)

