# Python Version Feature Demonstration Projects

Create 6 separate Python projects, each demonstrating new features introduced in specific Python versions.

## Project Structure

Each project will be in its own directory:
- `python_3_10_19/` - Features from Python 3.10.0 to 3.10.19
- `python_3_11_14/` - Features from Python 3.11.0 to 3.11.14  
- `python_3_12_12/` - Features from Python 3.12.0 to 3.12.12
- `python_3_13_9/` - Features from Python 3.13.0 to 3.13.9
- `python_3_14_0/` - Features from Python 3.14.0 (released October 2025)
- `python_3_15_0a1/` - Features from Python 3.15.0a1 (prerelease alpha 1, released October 2025)

## Implementation Details

### 1. Python 3.10.19 Project
**Location:** `python_3_10_19/`

**Features to demonstrate:**
- Structural Pattern Matching (PEP 634) - match/case statements
- Parenthesized Context Managers
- Union types using `|` syntax (PEP 604)
- Optional length-checking for zip() (PEP 618)
- Precise line numbers in tracebacks (PEP 626)
- TypeAlias annotation (PEP 613)
- ParamSpec for callable typing (PEP 612)

**Files:**
- `.tool-versions` - Contains `python 3.10.19`
- `pyproject.toml` - uv project configuration
- `demo_features.py` - Main demonstration script with extensive comments
- `README.md` - Project overview and usage instructions

### 2. Python 3.11.14 Project
**Location:** `python_3_11_14/`

**Features to demonstrate:**
- Exception Groups and except* (PEP 654)
- Fine-grained error locations in tracebacks (PEP 657)
- Self type (PEP 673)
- tomllib module for TOML parsing (PEP 680)
- Variadic generics (PEP 646)
- Arbitrary literal string type (PEP 675)
- Required/NotRequired in TypedDict (PEP 655)
- Task groups in asyncio

**Files:**
- `.tool-versions` - Contains `python 3.11.14`
- `pyproject.toml` - uv project configuration
- `demo_features.py` - Main demonstration script with extensive comments
- `README.md` - Project overview and usage instructions

### 3. Python 3.12.12 Project
**Location:** `python_3_12_12/`

**Features to demonstrate:**
- Type parameter syntax (PEP 695)
- Syntactic formalization of f-strings (PEP 701)
- Override decorator (PEP 698)
- Buffer protocol accessible in Python (PEP 688)
- Per-interpreter GIL (PEP 684)
- TypedDict for **kwargs typing (PEP 692)

**Files:**
- `.tool-versions` - Contains `python 3.12.12`
- `pyproject.toml` - uv project configuration
- `demo_features.py` - Main demonstration script with extensive comments
- `README.md` - Project overview and usage instructions

### 4. Python 3.13.9 Project
**Location:** `python_3_13_9/`

**Features to demonstrate:**
- Experimental JIT compiler
- GIL-free Python (PEP 703) - Optional disable-gil build
- Improved REPL with syntax highlighting
- Deferred evaluation of annotations (PEP 649) - Experimental
- Incremental garbage collector
- New typing features and improvements

**Files:**
- `.tool-versions` - Contains `python 3.13.9`
- `pyproject.toml` - uv project configuration
- `demo_features.py` - Main demonstration script with extensive comments
- `README.md` - Project overview and usage instructions

### 5. Python 3.14.0 Project
**Location:** `python_3_14_0/`

**Features to demonstrate:**
- Free-Threaded Python Support (PEP 779) - Official GIL-free support
- Deferred Evaluation of Annotations (PEP 649) - Now default
- Template String Literals (PEP 750) - t-strings for custom string processing
- Multiple Interpreters in Standard Library (PEP 734) - Sub-interpreter support
- Zstandard Compression Module (PEP 784) - compression.zstd module
- Simplified Exception Handling (PEP 758) - except/except* without brackets
- Syntax Highlighting in REPL - Enhanced interactive interpreter
- Zero-Overhead External Debugger Interface (PEP 768)
- UUID Versions 6-8 Support - Enhanced uuid module
- Control Flow Restrictions in finally Blocks (PEP 765) - Disallows return/break/continue in finally
- Improved C API Configuration (PEP 741)
- Experimental JIT Compiler - Included in official binaries

**Files:**
- `.tool-versions` - Contains `python 3.14.0`
- `pyproject.toml` - uv project configuration
- `demo_features.py` - Main demonstration script with extensive comments
- `README.md` - Project overview and usage instructions

### 6. Python 3.15.0a1 Project (Prerelease)
**Location:** `python_3_15_0a1/`

**Features to demonstrate:**
- UTF-8 as Default Encoding (PEP 686) - UTF-8 default for file operations
- Dedicated Profiling Package (PEP 799) - High-frequency sampling profiler
- PyBytesWriter C API (PEP 782) - Efficient bytes creation for C extensions
- Improved Error Messages - Attribute name suggestions on AttributeError

**Files:**
- `.tool-versions` - Contains `python 3.15.0a1`
- `pyproject.toml` - uv project configuration
- `demo_features.py` - Main demonstration script with extensive comments
- `README.md` - Project overview and usage instructions

**Note:** Python 3.15 is prerelease. Features may change before final release.

## Code Standards

- Each feature demonstration will include:
  - Extensive inline comments explaining the feature
  - Links to official PEP documentation or Python docs
  - Practical examples showing real-world usage
  - Clear section headers organizing features by PEP number

## uv Configuration

Each project will use uv with:
- `pyproject.toml` configured for the project
- Python version specified in `.tool-versions`
- Virtual environment managed by uv

