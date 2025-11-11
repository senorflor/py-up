"""
Python 3.10.0 to 3.10.19 Feature Demonstrations

This script demonstrates all new features introduced in Python 3.10,
from the initial 3.10.0 release through patch version 3.10.19.

Documentation: https://docs.python.org/3.10/whatsnew/3.10.html
"""


# ============================================================================
# PEP 634: Structural Pattern Matching (match/case statements)
# ============================================================================
# Introduced in Python 3.10.0
# Documentation: https://peps.python.org/pep-0634/
# Python Docs: https://docs.python.org/3.10/whatsnew/3.10.html#pep-634-structural-pattern-matching

def http_status_handler(status: int) -> str:
    """
    Demonstrate structural pattern matching with match/case statements.
    This replaces if/elif chains and provides more readable pattern matching.
    """
    match status:
        case 200:
            return "OK"
        case 400:
            return "Bad Request"
        case 401:
            return "Unauthorized"
        case 404:
            return "Not Found"
        case 500:
            return "Internal Server Error"
        case _:
            return "Unknown Status"

# Pattern matching with types
def process_data(value):
    """Demonstrate pattern matching with type checking."""
    match value:
        case int(x) if x > 0:
            return f"Positive integer: {x}"
        case int(x) if x < 0:
            return f"Negative integer: {x}"
        case str(s):
            return f"String: {s}"
        case list(items) if len(items) > 0:
            return f"Non-empty list with {len(items)} items"
        case list():
            return "Empty list"
        case _:
            return "Unknown type"


# ============================================================================
# PEP 604: Union Types using | syntax
# ============================================================================
# Introduced in Python 3.10.0
# Documentation: https://peps.python.org/pep-0604/
# Python Docs: https://docs.python.org/3.10/whatsnew/3.10.html#pep-604-new-union-operator

def add_numbers(a: int | float, b: int | float) -> int | float:
    """
    Demonstrate the new union type syntax using | instead of Union.
    This is more concise than typing.Union[int, float].
    """
    return a + b

# Before Python 3.10, you would write:
# from typing import Union
# def add_numbers(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
#     return a + b


# ============================================================================
# PEP 612: Parameter Specification Variables (ParamSpec)
# ============================================================================
# Introduced in Python 3.10.0
# Documentation: https://peps.python.org/pep-0612/
# Python Docs: https://docs.python.org/3.10/whatsnew/3.10.html#pep-612-parameter-specification-variables

from typing import Callable, ParamSpec, TypeVar

P = ParamSpec('P')
R = TypeVar('R')

def add_logging(func: Callable[P, R]) -> Callable[P, R]:
    """
    Demonstrate ParamSpec for preserving function signatures in decorators.
    This allows type checkers to understand that the decorated function
    maintains the same signature as the original.
    """
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        return func(*args, **kwargs)
    return wrapper

@add_logging
def greet(name: str, age: int) -> str:
    return f"Hello, {name}! You are {age} years old."


# ============================================================================
# PEP 613: Explicit Type Aliases
# ============================================================================
# Introduced in Python 3.10.0
# Documentation: https://peps.python.org/pep-0613/
# Python Docs: https://docs.python.org/3.10/whatsnew/3.10.html#pep-613-explicit-type-aliases

from typing import TypeAlias

# TypeAlias makes it explicit that this is a type alias, not a variable assignment
Vector: TypeAlias = list[float]
Matrix: TypeAlias = list[Vector]

def scale_vector(v: Vector, scalar: float) -> Vector:
    """Demonstrate explicit type aliases."""
    return [x * scalar for x in v]


# ============================================================================
# PEP 618: Optional Length-Checking for zip()
# ============================================================================
# Introduced in Python 3.10.0
# Documentation: https://peps.python.org/pep-0618/
# Python Docs: https://docs.python.org/3.10/whatsnew/3.10.html#pep-618-add-optional-length-checking-to-zip

def demonstrate_zip_strict():
    """
    Demonstrate the strict parameter in zip() for length checking.
    When strict=True, zip() raises ValueError if iterables have different lengths.
    """
    numbers = [1, 2, 3]
    letters = ['a', 'b', 'c']
    
    # Normal zip (doesn't check lengths)
    result = list(zip(numbers, letters))
    print(f"Normal zip: {result}")
    
    # Strict zip (raises ValueError if lengths differ)
    try:
        # This will work fine
        result_strict = list(zip(numbers, letters, strict=True))
        print(f"Strict zip (equal lengths): {result_strict}")
        
        # This will raise ValueError
        short_list = ['a', 'b']
        list(zip(numbers, short_list, strict=True))
    except ValueError as e:
        print(f"Strict zip caught length mismatch: {e}")


# ============================================================================
# PEP 626: Precise Line Numbers in Tracebacks
# ============================================================================
# Introduced in Python 3.10.0
# Documentation: https://peps.python.org/pep-0626/
# Python Docs: https://docs.python.org/3.10/whatsnew/3.10.html#pep-626-precise-line-numbers-for-debugging-and-other-tools

def demonstrate_precise_tracebacks():
    """
    Demonstrate precise line numbers in tracebacks.
    Python 3.10 provides more accurate line numbers in error messages,
    making debugging easier.
    """
    try:
        # This will raise ZeroDivisionError with precise line number
        result = 1 / 0
    except ZeroDivisionError as e:
        # The traceback will show the exact line where the error occurred
        print(f"Error caught: {e}")
        print("The traceback shows the precise line number where division by zero occurred")


# ============================================================================
# Parenthesized Context Managers
# ============================================================================
# Introduced in Python 3.10.0
# Documentation: https://docs.python.org/3.10/whatsnew/3.10.html#parenthesized-context-managers

def demonstrate_parenthesized_context_managers():
    """
    Demonstrate parenthesized context managers.
    Python 3.10 allows grouping multiple context managers using parentheses,
    making long with statements more readable.
    """
    # Before Python 3.10, you had to use backslashes for line continuation:
    # with open('file1.txt') as f1, \
    #      open('file2.txt') as f2:
    #     pass
    
    # Python 3.10 allows parentheses:
    try:
        with (
            open('file1.txt', 'w') as f1,
            open('file2.txt', 'w') as f2
        ):
            f1.write("Content from file1")
            f2.write("Content from file2")
    except FileNotFoundError:
        print("Note: File operations demonstrated conceptually")


# ============================================================================
# Interactive Demo Functions
# ============================================================================

def demo_pattern_matching():
    """Interactive demonstration of pattern matching."""
    print("\n" + "=" * 70)
    print("PEP 634: Structural Pattern Matching (match/case statements)")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0634/")
    print("\nPattern matching allows concise conditional logic with type checking.")
    
    while True:
        print("\n--- Pattern Matching Demo ---")
        print("1. HTTP Status Code Handler")
        print("2. Data Type Processor")
        print("3. Return to main menu")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == "1":
            try:
                status = int(input("Enter HTTP status code (e.g., 200, 404, 500): "))
                result = http_status_handler(status)
                print(f"\nStatus {status}: {result}")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        elif choice == "2":
            print("\nEnter a value to process:")
            print("Examples: 42, -5, 'hello', [1,2,3], []")
            user_input = input("Your value: ").strip()
            
            # Try to evaluate the input
            try:
                if user_input.startswith('['):
                    # List input
                    value = eval(user_input)
                elif user_input.startswith('"') or user_input.startswith("'"):
                    # String input
                    value = eval(user_input)
                elif '.' in user_input:
                    # Float input
                    value = float(user_input)
                else:
                    # Integer input
                    value = int(user_input)
                
                result = process_data(value)
                print(f"\nResult: {result}")
            except:
                result = process_data(user_input)
                print(f"\nResult: {result}")
        
        elif choice == "3":
            break
        else:
            print("Invalid option. Please try again.")


def demo_union_types():
    """Interactive demonstration of union types."""
    print("\n" + "=" * 70)
    print("PEP 604: Union Types using | syntax")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0604/")
    print("\nUnion types allow functions to accept multiple types using | syntax.")
    
    while True:
        try:
            print("\n--- Union Types Demo ---")
            print("Enter two numbers to add (integers or floats):")
            a_str = input("First number: ").strip()
            b_str = input("Second number: ").strip()
            
            # Convert to appropriate type
            if '.' in a_str:
                a = float(a_str)
            else:
                a = int(a_str)
            
            if '.' in b_str:
                b = float(b_str)
            else:
                b = int(b_str)
            
            result = add_numbers(a, b)
            print(f"\n{a} + {b} = {result}")
            print(f"Type of result: {type(result).__name__}")
            
            if input("\nTry again? (y/n): ").lower() != 'y':
                break
        except ValueError:
            print("Invalid input. Please enter numbers.")
        except KeyboardInterrupt:
            break


def demo_paramspec():
    """Interactive demonstration of ParamSpec."""
    print("\n" + "=" * 70)
    print("PEP 612: Parameter Specification Variables (ParamSpec)")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0612/")
    print("\nParamSpec preserves function signatures in decorators.")
    
    while True:
        try:
            print("\n--- ParamSpec Demo ---")
            name = input("Enter name: ").strip()
            age = int(input("Enter age: ").strip())
            
            result = greet(name, age)
            print(f"\n{result}")
            
            if input("\nTry again? (y/n): ").lower() != 'y':
                break
        except ValueError:
            print("Invalid input. Age must be a number.")
        except KeyboardInterrupt:
            break


def demo_typealias():
    """Interactive demonstration of TypeAlias."""
    print("\n" + "=" * 70)
    print("PEP 613: Explicit Type Aliases")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0613/")
    print("\nTypeAlias makes type aliases explicit and clear.")
    
    while True:
        try:
            print("\n--- TypeAlias Demo ---")
            print("Enter vector values (comma-separated floats, e.g., 1.0,2.0,3.0):")
            vector_str = input("Vector: ").strip()
            vector = [float(x.strip()) for x in vector_str.split(',')]
            
            scalar = float(input("Enter scalar multiplier: ").strip())
            
            scaled = scale_vector(vector, scalar)
            print(f"\nOriginal vector: {vector}")
            print(f"Scalar: {scalar}")
            print(f"Scaled vector: {scaled}")
            
            if input("\nTry again? (y/n): ").lower() != 'y':
                break
        except ValueError:
            print("Invalid input. Please enter numbers.")
        except KeyboardInterrupt:
            break


def demo_zip_strict():
    """Interactive demonstration of zip() strict parameter."""
    print("\n" + "=" * 70)
    print("PEP 618: Optional Length-Checking for zip()")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0618/")
    print("\nzip() strict=True ensures all iterables have the same length.")
    
    while True:
        try:
            print("\n--- zip() strict Demo ---")
            print("Enter first list (comma-separated, e.g., 1,2,3):")
            list1_str = input("List 1: ").strip()
            list1 = [x.strip() for x in list1_str.split(',')]
            
            print("Enter second list (comma-separated, e.g., a,b,c):")
            list2_str = input("List 2: ").strip()
            list2 = [x.strip() for x in list2_str.split(',')]
            
            print("\n--- Normal zip() ---")
            result_normal = list(zip(list1, list2))
            print(f"Result: {result_normal}")
            
            print("\n--- Strict zip() ---")
            try:
                result_strict = list(zip(list1, list2, strict=True))
                print(f"Result: {result_strict}")
                print("✓ Lists have equal length!")
            except ValueError as e:
                print(f"✗ Error: {e}")
                print("Lists have different lengths!")
            
            if input("\nTry again? (y/n): ").lower() != 'y':
                break
        except KeyboardInterrupt:
            break


def demo_tracebacks():
    """Interactive demonstration of precise tracebacks."""
    print("\n" + "=" * 70)
    print("PEP 626: Precise Line Numbers in Tracebacks")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0626/")
    print("\nPython 3.10 provides more accurate line numbers in error messages.")
    
    print("\n--- Precise Tracebacks Demo ---")
    print("This will trigger an error to show precise line numbers.")
    input("Press Enter to continue...")
    
    try:
        # This will raise ZeroDivisionError with precise line number
        result = 1 / 0
    except ZeroDivisionError as e:
        print(f"\nError caught: {e}")
        print("The traceback shows the exact line number where division by zero occurred")
        print("(Check the full traceback above for precise line information)")


def demo_context_managers():
    """Interactive demonstration of parenthesized context managers."""
    print("\n" + "=" * 70)
    print("Parenthesized Context Managers")
    print("=" * 70)
    print("Documentation: https://docs.python.org/3.10/whatsnew/3.10.html#parenthesized-context-managers")
    print("\nPython 3.10 allows grouping multiple context managers using parentheses.")
    
    print("\n--- Parenthesized Context Managers Demo ---")
    filename1 = input("Enter first filename (or press Enter for 'demo1.txt'): ").strip() or "demo1.txt"
    filename2 = input("Enter second filename (or press Enter for 'demo2.txt'): ").strip() or "demo2.txt"
    
    try:
        with (
            open(filename1, 'w') as f1,
            open(filename2, 'w') as f2
        ):
            f1.write("Content from file1")
            f2.write("Content from file2")
        print(f"\n✓ Successfully wrote to {filename1} and {filename2}")
        print("Notice how multiple context managers are grouped with parentheses!")
    except Exception as e:
        print(f"\n✗ Error: {e}")


def run_all_demos():
    """Run all demonstrations automatically."""
    print("\n" + "=" * 70)
    print("Running All Demonstrations")
    print("=" * 70)
    
    print("\n1. Structural Pattern Matching (PEP 634)")
    print("-" * 70)
    print(f"HTTP 200: {http_status_handler(200)}")
    print(f"HTTP 404: {http_status_handler(404)}")
    print(f"HTTP 999: {http_status_handler(999)}")
    print(f"Process positive int: {process_data(42)}")
    print(f"Process string: {process_data('hello')}")
    print(f"Process list: {process_data([1, 2, 3])}")
    
    print("\n2. Union Types using | syntax (PEP 604)")
    print("-" * 70)
    print(f"add_numbers(5, 3.5) = {add_numbers(5, 3.5)}")
    print(f"add_numbers(10, 20) = {add_numbers(10, 20)}")
    
    print("\n3. ParamSpec (PEP 612)")
    print("-" * 70)
    result = greet("Alice", 30)
    print(f"Result: {result}")
    
    print("\n4. TypeAlias (PEP 613)")
    print("-" * 70)
    vector = [1.0, 2.0, 3.0]
    scaled = scale_vector(vector, 2.0)
    print(f"Original vector: {vector}")
    print(f"Scaled vector: {scaled}")
    
    print("\n5. zip() with strict parameter (PEP 618)")
    print("-" * 70)
    demonstrate_zip_strict()
    
    print("\n6. Precise Line Numbers in Tracebacks (PEP 626)")
    print("-" * 70)
    demonstrate_precise_tracebacks()
    
    print("\n7. Parenthesized Context Managers")
    print("-" * 70)
    demonstrate_parenthesized_context_managers()
    print("Parenthesized context managers allow cleaner multi-line with statements")
    
    print("\n" + "=" * 70)
    print("All demonstrations complete!")
    print("=" * 70)


def main_menu():
    """Display main menu and handle user selection."""
    while True:
        print("\n" + "=" * 70)
        print("Python 3.10.0 to 3.10.19 Feature Demonstrations")
        print("=" * 70)
        print("\nSelect a feature to explore:")
        print("  [1] Structural Pattern Matching (PEP 634)")
        print("  [2] Union Types using | syntax (PEP 604)")
        print("  [3] ParamSpec (PEP 612)")
        print("  [4] TypeAlias (PEP 613)")
        print("  [5] zip() with strict parameter (PEP 618)")
        print("  [6] Precise Line Numbers in Tracebacks (PEP 626)")
        print("  [7] Parenthesized Context Managers")
        print("  [8] Run All Demos")
        print("  [0] Exit")
        
        choice = input("\nEnter your choice (0-8): ").strip()
        
        if choice == "1":
            demo_pattern_matching()
        elif choice == "2":
            demo_union_types()
        elif choice == "3":
            demo_paramspec()
        elif choice == "4":
            demo_typealias()
        elif choice == "5":
            demo_zip_strict()
        elif choice == "6":
            demo_tracebacks()
        elif choice == "7":
            demo_context_managers()
        elif choice == "8":
            run_all_demos()
            input("\nPress Enter to return to menu...")
        elif choice == "0":
            print("\nThank you for exploring Python 3.10 features!")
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

