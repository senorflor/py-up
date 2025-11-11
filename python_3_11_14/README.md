# Python 3.11.14 Feature Demonstrations

This project demonstrates all new features introduced in Python 3.11, from version 3.11.0 through patch version 3.11.14.

## Features Demonstrated

- **PEP 654**: Exception Groups and except* syntax
- **PEP 657**: Fine-grained error locations in tracebacks
- **PEP 673**: Self type for method chaining
- **PEP 680**: tomllib module for TOML parsing
- **PEP 646**: Variadic generics with TypeVarTuple
- **PEP 675**: Arbitrary literal string type (LiteralString)
- **PEP 655**: Required/NotRequired in TypedDict
- **Task Groups**: asyncio.TaskGroup for managing concurrent tasks

## Setup

This project uses `uv` for dependency management and requires Python 3.11.14.

1. Install `uv` if you haven't already:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. The `.tool-versions` file specifies Python 3.11.14 for version managers like `asdf`.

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

- [What's New in Python 3.11](https://docs.python.org/3.11/whatsnew/3.11.html)
- [PEP 654 - Exception Groups](https://peps.python.org/pep-0654/)
- [PEP 657 - Fine-Grained Error Locations](https://peps.python.org/pep-0657/)
- [PEP 673 - Self Type](https://peps.python.org/pep-0673/)
- [PEP 680 - tomllib](https://peps.python.org/pep-0680/)
- [PEP 646 - Variadic Generics](https://peps.python.org/pep-0646/)
- [PEP 675 - LiteralString](https://peps.python.org/pep-0675/)
- [PEP 655 - Required/NotRequired](https://peps.python.org/pep-0655/)

