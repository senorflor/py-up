# Python 3.10.19 Feature Demonstrations

This project demonstrates all new features introduced in Python 3.10, from version 3.10.0 through patch version 3.10.19.

## Features Demonstrated

- **PEP 634**: Structural Pattern Matching (match/case statements)
- **PEP 604**: Union types using `|` syntax
- **PEP 612**: Parameter Specification Variables (ParamSpec)
- **PEP 613**: Explicit Type Aliases
- **PEP 618**: Optional length-checking for zip()
- **PEP 626**: Precise line numbers in tracebacks
- **Parenthesized Context Managers**: Improved readability for multiple context managers

## Setup

This project uses `uv` for dependency management and requires Python 3.10.19.

1. Install `uv` if you haven't already:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. The `.tool-versions` file specifies Python 3.10.19 for version managers like `asdf`.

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

- [What's New in Python 3.10](https://docs.python.org/3.10/whatsnew/3.10.html)
- [PEP 634 - Structural Pattern Matching](https://peps.python.org/pep-0634/)
- [PEP 604 - Union Types](https://peps.python.org/pep-0604/)
- [PEP 612 - ParamSpec](https://peps.python.org/pep-0612/)
- [PEP 613 - TypeAlias](https://peps.python.org/pep-0613/)
- [PEP 618 - zip() strict parameter](https://peps.python.org/pep-0618/)
- [PEP 626 - Precise Line Numbers](https://peps.python.org/pep-0626/)

