"""
Python 3.12.0 to 3.12.12 Feature Demonstrations

This script demonstrates all new features introduced in Python 3.12,
from the initial 3.12.0 release through patch version 3.12.12.

Documentation: https://docs.python.org/3.12/whatsnew/3.12.html
"""

from typing import override, TypedDict, TypeVar, Generic

# ============================================================================
# PEP 695: Type Parameter Syntax
# ============================================================================
# Introduced in Python 3.12.0
# Documentation: https://peps.python.org/pep-0695/
# Python Docs: https://docs.python.org/3.12/whatsnew/3.12.html#pep-695-type-parameter-syntax

# New syntax for generic classes and functions
class Box[T]:
    """
    Demonstrate the new type parameter syntax.
    Instead of: class Box(Generic[T]): ...
    We can now write: class Box[T]:
    """
    def __init__(self, content: T):
        self.content = content
    
    def get(self) -> T:
        return self.content
    
    def set(self, value: T) -> None:
        self.content = value


# Generic functions with type parameters
def identity[T](value: T) -> T:
    """Demonstrate type parameter syntax for functions."""
    return value


# ============================================================================
# PEP 701: Syntactic Formalization of f-strings
# ============================================================================
# Introduced in Python 3.12.0
# Documentation: https://peps.python.org/pep-0701/
# Python Docs: https://docs.python.org/3.12/whatsnew/3.12.html#pep-701-syntactic-formalization-of-f-strings

def demonstrate_fstring_improvements():
    """
    Demonstrate improved f-string capabilities.
    Python 3.12 allows more complex expressions and nested quotes in f-strings.
    """
    value = 42
    
    # Self-documenting expressions with = specifier
    print(f"{value=}")  # Output: value=42
    print(f"{value = }")  # Output: value = 42
    print(f"{value**2=}")  # Output: value**2=1764
    
    # Nested quotes are now allowed
    name = "Alice"
    print(f'{f"Hello, {name}!"}')  # Nested f-strings work
    
    # Multi-line expressions
    items = [1, 2, 3]
    print(f"{items[:2] = }")  # Output: items[:2] = [1, 2]
    
    # More complex expressions
    data = {"key": "value"}
    print(f"{data.get('key', 'default')=}")  # Output: data.get('key', 'default')='value'


# ============================================================================
# PEP 698: Override Decorator for Static Typing
# ============================================================================
# Introduced in Python 3.12.0
# Documentation: https://peps.python.org/pep-0698/
# Python Docs: https://docs.python.org/3.12/whatsnew/3.12.html#pep-698-override-decorator-for-static-typing

class Base:
    """Base class for override demonstration."""
    
    def method(self) -> str:
        return "Base method"
    
    def compute(self, x: int) -> int:
        return x * 2


class Derived(Base):
    """Demonstrate @override decorator."""
    
    @override
    def method(self) -> str:
        """This decorator ensures we're actually overriding a base method."""
        return "Derived method"
    
    @override
    def compute(self, x: int) -> int:
        """Type checkers will verify this matches the base signature."""
        return x * 3
    
    # @override
    # def non_existent(self):  # This would cause a type checker error!
    #     pass


# ============================================================================
# PEP 688: Making the Buffer Protocol Accessible in Python
# ============================================================================
# Introduced in Python 3.12.0
# Documentation: https://peps.python.org/pep-0688/
# Python Docs: https://docs.python.org/3.12/whatsnew/3.12.html#pep-688-making-the-buffer-protocol-accessible-in-python

import collections.abc

class BufferView:
    """
    Demonstrate implementing the buffer protocol in Python.
    This allows objects to be used with memoryview and other buffer consumers.
    """
    def __init__(self, data: bytes):
        self._data = data
    
    def __buffer__(self, flags: int) -> memoryview:
        """Implement the buffer protocol."""
        return memoryview(self._data)


# ============================================================================
# PEP 684: A Per-Interpreter GIL
# ============================================================================
# Introduced in Python 3.12.0
# Documentation: https://peps.python.org/pep-0684/
# Python Docs: https://docs.python.org/3.12/whatsnew/3.12.html#pep-684-a-per-interpreter-gil

def demonstrate_per_interpreter_gil():
    """
    Demonstrate per-interpreter GIL.
    Note: This feature requires using the subinterpreters module and is
    primarily useful for C extensions and embedding scenarios.
    The GIL is now per-interpreter, allowing true parallelism between interpreters.
    """
    try:
        import _xxsubinterpreters as subinterpreters
        print("Subinterpreters module available")
        print("Per-interpreter GIL allows multiple interpreters to run in parallel")
        # Note: Actual subinterpreter usage requires C API or ctypes
    except ImportError:
        print("Subinterpreters module not available in standard build")
        print("Per-interpreter GIL is a low-level feature for C extensions")


# ============================================================================
# PEP 692: Using TypedDict for more precise **kwargs typing
# ============================================================================
# Introduced in Python 3.12.0
# Documentation: https://peps.python.org/pep-0692/
# Python Docs: https://docs.python.org/3.12/whatsnew/3.12.html#pep-692-using-typeddict-for-more-precise-kwargs-typing

class DatabaseConfig(TypedDict):
    """TypedDict for kwargs typing."""
    host: str
    port: int
    timeout: int


def connect_to_database(**kwargs: DatabaseConfig) -> None:
    """
    Demonstrate TypedDict for **kwargs typing.
    This provides type safety for keyword arguments.
    """
    print(f"Connecting to {kwargs['host']}:{kwargs['port']}")
    print(f"Timeout: {kwargs['timeout']} seconds")


# ============================================================================
# Interactive Demo Functions
# ============================================================================

def demo_type_parameters():
    """Interactive demonstration of type parameter syntax."""
    print("\n" + "=" * 70)
    print("PEP 695: Type Parameter Syntax")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0695/")
    print("\nPython 3.12 introduces cleaner syntax for generic classes and functions.")
    
    while True:
        print("\n--- Type Parameter Syntax Demo ---")
        print("1. Create Box with value")
        print("2. Use identity function")
        print("3. Return to main menu")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == "1":
            print("\nEnter a value for the Box:")
            value = input("Value: ").strip()
            # Try to determine type
            try:
                if '.' in value:
                    typed_value = float(value)
                    box = Box[float](typed_value)
                else:
                    typed_value = int(value)
                    box = Box[int](typed_value)
            except ValueError:
                typed_value = value
                box = Box[str](typed_value)
            
            print(f"\nBox created: {box.get()}")
            print(f"Type: {type(box.get()).__name__}")
        
        elif choice == "2":
            print("\nEnter a value for identity function:")
            value = input("Value: ").strip()
            try:
                if '.' in value:
                    typed_value = float(value)
                    result = identity(typed_value)
                else:
                    typed_value = int(value)
                    result = identity(typed_value)
            except ValueError:
                result = identity(value)
            
            print(f"\nIdentity result: {result}")
            print(f"Type preserved: {type(result).__name__}")
        
        elif choice == "3":
            break
        else:
            print("Invalid option. Please try again.")


def demo_fstrings():
    """Interactive demonstration of improved f-strings."""
    print("\n" + "=" * 70)
    print("PEP 701: Syntactic Formalization of f-strings")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0701/")
    print("\nPython 3.12 allows more complex expressions in f-strings.")
    
    while True:
        print("\n--- Improved f-strings Demo ---")
        print("Enter a number:")
        try:
            value = int(input("Number: ").strip())
            
            print("\n--- Self-documenting expressions ---")
            print(f"{value=}")
            print(f"{value = }")
            print(f"{value**2=}")
            print(f"{value**3=}")
            
            print("\n--- Complex expressions ---")
            items = list(range(1, value + 1))
            print(f"{items[:3] = }")
            print(f"{sum(items) = }")
            
            if input("\nTry again? (y/n): ").lower() != 'y':
                break
        except ValueError:
            print("Invalid input. Please enter a number.")


def demo_override():
    """Interactive demonstration of override decorator."""
    print("\n" + "=" * 70)
    print("PEP 698: Override Decorator for Static Typing")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0698/")
    print("\n@override ensures methods actually override base class methods.")
    
    print("\n--- Override Decorator Demo ---")
    base = Base()
    derived = Derived()
    
    print("\nBase class methods:")
    print(f"  method(): {base.method()}")
    print(f"  compute(5): {base.compute(5)}")
    
    print("\nDerived class methods (with @override):")
    print(f"  method(): {derived.method()}")
    
    try:
        x = int(input("\nEnter a number for compute(): ").strip())
        print(f"  compute({x}): {derived.compute(x)}")
    except ValueError:
        print("Using default value 5")
        print(f"  compute(5): {derived.compute(5)}")
    
    print("\nNote: @override decorator helps type checkers verify method overrides")


def demo_buffer_protocol():
    """Interactive demonstration of buffer protocol."""
    print("\n" + "=" * 70)
    print("PEP 688: Making the Buffer Protocol Accessible in Python")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0688/")
    print("\nPython 3.12 allows implementing the buffer protocol in Python.")
    
    print("\n--- Buffer Protocol Demo ---")
    text = input("Enter text to create buffer (or press Enter for default): ").strip()
    if not text:
        text = "Hello, World!"
    
    buffer_view = BufferView(text.encode())
    view = memoryview(buffer_view)
    
    print(f"\nBuffer created from: {text}")
    print(f"Buffer bytes: {view.tobytes()}")
    print(f"Buffer length: {len(view)}")


def demo_per_interpreter_gil():
    """Interactive demonstration of per-interpreter GIL."""
    print("\n" + "=" * 70)
    print("PEP 684: A Per-Interpreter GIL")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0684/")
    print("\nEach subinterpreter has its own GIL, enabling true parallelism.")
    
    demonstrate_per_interpreter_gil()


def demo_typeddict_kwargs():
    """Interactive demonstration of TypedDict for kwargs."""
    print("\n" + "=" * 70)
    print("PEP 692: Using TypedDict for more precise **kwargs typing")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0692/")
    print("\nTypedDict provides type safety for keyword arguments.")
    
    while True:
        print("\n--- TypedDict kwargs Demo ---")
        host = input("Database host (default: localhost): ").strip() or "localhost"
        
        try:
            port = int(input("Database port (default: 5432): ").strip() or "5432")
            timeout = int(input("Timeout in seconds (default: 30): ").strip() or "30")
            
            connect_to_database(host=host, port=port, timeout=timeout)
            
            if input("\nTry again? (y/n): ").lower() != 'y':
                break
        except ValueError:
            print("Invalid input. Please enter numbers for port and timeout.")


def run_all_demos():
    """Run all demonstrations automatically."""
    print("\n" + "=" * 70)
    print("Running All Demonstrations")
    print("=" * 70)
    
    print("\n1. Type Parameter Syntax (PEP 695)")
    print("-" * 70)
    int_box = Box[int](42)
    str_box = Box[str]("hello")
    print(f"Integer box: {int_box.get()}")
    print(f"String box: {str_box.get()}")
    print(f"Identity function: {identity(123)}")
    print(f"Identity function: {identity('test')}")
    
    print("\n2. Improved f-strings (PEP 701)")
    print("-" * 70)
    demonstrate_fstring_improvements()
    
    print("\n3. Override Decorator (PEP 698)")
    print("-" * 70)
    base = Base()
    derived = Derived()
    print(f"Base method: {base.method()}")
    print(f"Derived method: {derived.method()}")
    print(f"Base compute(5): {base.compute(5)}")
    print(f"Derived compute(5): {derived.compute(5)}")
    
    print("\n4. Buffer Protocol (PEP 688)")
    print("-" * 70)
    buffer_view = BufferView(b"Hello, World!")
    view = memoryview(buffer_view)
    print(f"Buffer view: {view.tobytes()}")
    
    print("\n5. Per-Interpreter GIL (PEP 684)")
    print("-" * 70)
    demonstrate_per_interpreter_gil()
    
    print("\n6. TypedDict for **kwargs (PEP 692)")
    print("-" * 70)
    connect_to_database(host="localhost", port=5432, timeout=30)
    
    print("\n" + "=" * 70)
    print("All demonstrations complete!")
    print("=" * 70)


def main_menu():
    """Display main menu and handle user selection."""
    while True:
        print("\n" + "=" * 70)
        print("Python 3.12.0 to 3.12.12 Feature Demonstrations")
        print("=" * 70)
        print("\nSelect a feature to explore:")
        print("  [1] Type Parameter Syntax (PEP 695)")
        print("  [2] Improved f-strings (PEP 701)")
        print("  [3] Override Decorator (PEP 698)")
        print("  [4] Buffer Protocol (PEP 688)")
        print("  [5] Per-Interpreter GIL (PEP 684)")
        print("  [6] TypedDict for **kwargs (PEP 692)")
        print("  [7] Run All Demos")
        print("  [0] Exit")
        
        choice = input("\nEnter your choice (0-7): ").strip()
        
        if choice == "1":
            demo_type_parameters()
        elif choice == "2":
            demo_fstrings()
        elif choice == "3":
            demo_override()
        elif choice == "4":
            demo_buffer_protocol()
        elif choice == "5":
            demo_per_interpreter_gil()
        elif choice == "6":
            demo_typeddict_kwargs()
        elif choice == "7":
            run_all_demos()
            input("\nPress Enter to return to menu...")
        elif choice == "0":
            print("\nThank you for exploring Python 3.12 features!")
            break
        else:
            print("Invalid choice. Please try again.")


# ============================================================================
# Main demonstration function
# ============================================================================

def main():
    """Run interactive feature demonstrations."""
    main_menu()


if __name__ == "__main__":
    main()

