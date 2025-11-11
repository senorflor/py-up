"""
Python 3.11.0 to 3.11.14 Feature Demonstrations

This script demonstrates all new features introduced in Python 3.11,
from the initial 3.11.0 release through patch version 3.11.14.

Documentation: https://docs.python.org/3.11/whatsnew/3.11.html
"""

import asyncio
from typing import Required, NotRequired, TypedDict, LiteralString, Self
from typing import TypeVarTuple, Generic

# ============================================================================
# PEP 654: Exception Groups and except*
# ============================================================================
# Introduced in Python 3.11.0
# Documentation: https://peps.python.org/pep-0654/
# Python Docs: https://docs.python.org/3.11/whatsnew/3.11.html#pep-654-exception-groups-and-except

def demonstrate_exception_groups():
    """
    Demonstrate exception groups and the new except* syntax.
    Exception groups allow raising and handling multiple exceptions simultaneously,
    which is useful for concurrent operations.
    """
    try:
        # Raise multiple exceptions in an exception group
        raise ExceptionGroup(
            "Multiple errors occurred",
            [
                ValueError("Invalid value: -1"),
                TypeError("Expected int, got str"),
                KeyError("missing_key")
            ]
        )
    except* ValueError as e:
        print(f"Caught ValueError: {e.exceptions}")
    except* TypeError as e:
        print(f"Caught TypeError: {e.exceptions}")
    except* KeyError as e:
        print(f"Caught KeyError: {e.exceptions}")


# ============================================================================
# PEP 657: Fine-Grained Error Locations in Tracebacks
# ============================================================================
# Introduced in Python 3.11.0
# Documentation: https://peps.python.org/pep-0657/
# Python Docs: https://docs.python.org/3.11/whatsnew/3.11.html#pep-657-fine-grained-error-locations-in-tracebacks

def demonstrate_fine_grained_errors():
    """
    Demonstrate fine-grained error locations in tracebacks.
    Python 3.11 shows exactly which part of an expression caused an error,
    making debugging much easier.
    """
    try:
        # This will show exactly which part of the expression failed
        data = {
            "items": [1, 2, 3],
            "count": 3
        }
        # The error will point to the exact part: data["items"][10]
        result = data["items"][10] + data["count"]
    except (IndexError, KeyError) as e:
        # Python 3.11 tracebacks show the exact location: data["items"][10]
        # with a caret (^) pointing to the problematic part
        print(f"Error caught: {e}")
        print("The traceback will show the exact location with a caret marker")


# ============================================================================
# PEP 673: Self Type
# ============================================================================
# Introduced in Python 3.11.0
# Documentation: https://peps.python.org/pep-0673/
# Python Docs: https://docs.python.org/3.11/whatsnew/3.11.html#pep-673-self-type

class Builder:
    """Demonstrate Self type for method chaining."""
    
    def __init__(self):
        self.value = 0
    
    def add(self, amount: int) -> Self:
        """Return Self to allow method chaining."""
        self.value += amount
        return self
    
    def multiply(self, factor: int) -> Self:
        """Return Self to allow method chaining."""
        self.value *= factor
        return self
    
    def reset(self) -> Self:
        """Return Self to allow method chaining."""
        self.value = 0
        return self


# ============================================================================
# PEP 680: tomllib Module for TOML Parsing
# ============================================================================
# Introduced in Python 3.11.0
# Documentation: https://peps.python.org/pep-0680/
# Python Docs: https://docs.python.org/3.11/whatsnew/3.11.html#pep-680-tomllib-support-for-parsing-toml-in-the-standard-library

import tomllib

def demonstrate_tomllib():
    """Demonstrate the new tomllib module for parsing TOML files."""
    toml_data = """
    title = "Example Configuration"
    version = "1.0.0"
    
    [database]
    host = "localhost"
    port = 5432
    ssl = true
    
    [features]
    enabled = ["feature1", "feature2"]
    """
    
    # Parse TOML string
    config = tomllib.loads(toml_data)
    print(f"Title: {config['title']}")
    print(f"Database host: {config['database']['host']}")
    print(f"Database port: {config['database']['port']}")
    print(f"Enabled features: {config['features']['enabled']}")
    
    # Note: tomllib.loads() is for strings, tomllib.load() is for files
    # Example with file:
    # with open('config.toml', 'rb') as f:
    #     config = tomllib.load(f)


# ============================================================================
# PEP 646: Variadic Generics
# ============================================================================
# Introduced in Python 3.11.0
# Documentation: https://peps.python.org/pep-0646/
# Python Docs: https://docs.python.org/3.11/whatsnew/3.11.html#pep-646-variadic-generics

Ts = TypeVarTuple('Ts')

class Array(Generic[*Ts]):
    """
    Demonstrate variadic generics with TypeVarTuple.
    This allows defining generic classes that accept an arbitrary number of type parameters.
    """
    def __init__(self, *values: *Ts):
        self.values = values
    
    def get(self, index: int):
        """Get value at index."""
        return self.values[index]


# ============================================================================
# PEP 675: Arbitrary Literal String Type
# ============================================================================
# Introduced in Python 3.11.0
# Documentation: https://peps.python.org/pep-0675/
# Python Docs: https://docs.python.org/3.11/whatsnew/3.11.html#pep-675-arbitrary-literal-string-type

def execute_sql(query: LiteralString) -> None:
    """
    Demonstrate LiteralString for SQL injection prevention.
    LiteralString ensures that only string literals (not variables) can be passed,
    helping prevent SQL injection attacks.
    """
    # This is allowed - literal string
    execute_sql("SELECT * FROM users")
    
    # This would be flagged by type checkers - variable string
    # user_input = input("Enter query: ")
    # execute_sql(user_input)  # Type checker error!


# ============================================================================
# PEP 655: Required/NotRequired in TypedDict
# ============================================================================
# Introduced in Python 3.11.0
# Documentation: https://peps.python.org/pep-0655/
# Python Docs: https://docs.python.org/3.11/whatsnew/3.11.html#pep-655-marking-individual-typeddict-items-as-required-or-potentially-missing

class Movie(TypedDict):
    """Demonstrate Required and NotRequired in TypedDict."""
    title: Required[str]  # Must be provided
    year: NotRequired[int]  # Optional
    director: Required[str]  # Must be provided
    rating: NotRequired[float]  # Optional


# ============================================================================
# Task Groups in asyncio
# ============================================================================
# Introduced in Python 3.11.0
# Documentation: https://docs.python.org/3.11/whatsnew/3.11.html#task-groups

async def demonstrate_task_groups():
    """
    Demonstrate asyncio.TaskGroup for managing multiple async tasks.
    Task groups automatically handle cancellation and ensure all tasks complete
    or are cancelled together.
    """
    async def task1():
        await asyncio.sleep(0.1)
        print("Task 1 completed")
        return "result1"
    
    async def task2():
        await asyncio.sleep(0.2)
        print("Task 2 completed")
        return "result2"
    
    async def task3():
        await asyncio.sleep(0.15)
        print("Task 3 completed")
        return "result3"
    
    # TaskGroup ensures all tasks complete or are cancelled together
    async with asyncio.TaskGroup() as tg:
        result1 = tg.create_task(task1())
        result2 = tg.create_task(task2())
        result3 = tg.create_task(task3())
    
    # All tasks are guaranteed to be complete at this point
    print(f"All tasks completed: {result1.result()}, {result2.result()}, {result3.result()}")


# ============================================================================
# Interactive Demo Functions
# ============================================================================

def demo_exception_groups():
    """Interactive demonstration of exception groups."""
    print("\n" + "=" * 70)
    print("PEP 654: Exception Groups and except*")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0654/")
    print("\nException groups allow raising and handling multiple exceptions simultaneously.")
    
    while True:
        print("\n--- Exception Groups Demo ---")
        print("Choose exceptions to raise:")
        print("1. ValueError")
        print("2. TypeError")
        print("3. KeyError")
        print("4. All three")
        print("5. Return to main menu")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        exceptions = []
        if choice == "1" or choice == "4":
            exceptions.append(ValueError("Invalid value: -1"))
        if choice == "2" or choice == "4":
            exceptions.append(TypeError("Expected int, got str"))
        if choice == "3" or choice == "4":
            exceptions.append(KeyError("missing_key"))
        
        if choice == "5":
            break
        
        if exceptions:
            try:
                raise ExceptionGroup("Multiple errors occurred", exceptions)
            except* ValueError as e:
                print(f"✓ Caught ValueError: {e.exceptions}")
            except* TypeError as e:
                print(f"✓ Caught TypeError: {e.exceptions}")
            except* KeyError as e:
                print(f"✓ Caught KeyError: {e.exceptions}")


def demo_fine_grained_errors():
    """Interactive demonstration of fine-grained errors."""
    print("\n" + "=" * 70)
    print("PEP 657: Fine-Grained Error Locations in Tracebacks")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0657/")
    print("\nPython 3.11 shows exactly which part of an expression caused an error.")
    
    print("\n--- Fine-Grained Errors Demo ---")
    print("This will trigger an error to show precise location markers.")
    input("Press Enter to continue...")
    
    try:
        data = {
            "items": [1, 2, 3],
            "count": 3
        }
        index = int(input("Enter index to access (0-2, or 10 to trigger error): "))
        result = data["items"][index] + data["count"]
        print(f"Result: {result}")
    except (IndexError, KeyError) as e:
        print(f"\nError caught: {e}")
        print("The traceback shows the exact location with a caret (^) marker")


def demo_self_type():
    """Interactive demonstration of Self type."""
    print("\n" + "=" * 70)
    print("PEP 673: Self Type")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0673/")
    print("\nSelf type allows method chaining with proper type hints.")
    
    while True:
        print("\n--- Self Type Demo ---")
        builder = Builder()
        
        try:
            add1 = int(input("Enter first number to add: "))
            builder.add(add1)
            
            multiply = int(input("Enter multiplier: "))
            builder.multiply(multiply)
            
            add2 = int(input("Enter second number to add: "))
            builder.add(add2)
            
            print(f"\nFinal value: {builder.value}")
            print("Notice how methods return Self, enabling method chaining!")
            
            if input("\nTry again? (y/n): ").lower() != 'y':
                break
        except ValueError:
            print("Invalid input. Please enter numbers.")
        except KeyboardInterrupt:
            break


def demo_tomllib():
    """Interactive demonstration of tomllib."""
    print("\n" + "=" * 70)
    print("PEP 680: tomllib Module for TOML Parsing")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0680/")
    print("\nPython 3.11 includes built-in TOML parsing support.")
    
    while True:
        print("\n--- tomllib Demo ---")
        print("Enter TOML data (or press Enter for example):")
        toml_input = input().strip()
        
        if not toml_input:
            toml_input = """
title = "Example Configuration"
version = "1.0.0"

[database]
host = "localhost"
port = 5432
ssl = true

[features]
enabled = ["feature1", "feature2"]
"""
        
        try:
            config = tomllib.loads(toml_input)
            print("\n✓ Parsed TOML successfully!")
            print("\nParsed configuration:")
            for key, value in config.items():
                print(f"  {key}: {value}")
        except Exception as e:
            print(f"\n✗ Error parsing TOML: {e}")
        
        if input("\nTry again? (y/n): ").lower() != 'y':
            break


def demo_variadic_generics():
    """Interactive demonstration of variadic generics."""
    print("\n" + "=" * 70)
    print("PEP 646: Variadic Generics")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0646/")
    print("\nVariadic generics allow generic classes with arbitrary type parameters.")
    
    while True:
        print("\n--- Variadic Generics Demo ---")
        print("Enter values for Array (comma-separated):")
        print("Example: 1, hello, 3.14")
        values_str = input("Values: ").strip()
        
        if values_str:
            values = [v.strip() for v in values_str.split(',')]
            # Try to convert to appropriate types
            typed_values = []
            for v in values:
                try:
                    if '.' in v:
                        typed_values.append(float(v))
                    else:
                        typed_values.append(int(v))
                except ValueError:
                    typed_values.append(v)
            
            arr = Array(*typed_values)
            print(f"\nArray values: {arr.values}")
            print(f"Array type: {type(arr)}")
            
            try:
                index = int(input(f"\nEnter index to access (0-{len(arr.values)-1}): "))
                print(f"Value at index {index}: {arr.get(index)}")
            except (ValueError, IndexError):
                print("Invalid index")
        else:
            # Default example
            arr = Array(1, "hello", 3.14)
            print(f"\nDefault example - Array values: {arr.values}")
        
        if input("\nTry again? (y/n): ").lower() != 'y':
            break


def demo_literal_string():
    """Interactive demonstration of LiteralString."""
    print("\n" + "=" * 70)
    print("PEP 675: Arbitrary Literal String Type")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0675/")
    print("\nLiteralString ensures only string literals can be passed (type safety).")
    
    print("\n--- LiteralString Demo ---")
    print("LiteralString is a type-checking feature.")
    print("Type checkers will flag if variables are passed instead of literals.")
    print("\nExample (this would work at runtime but type checker would flag):")
    print("  user_input = input('Enter query: ')")
    print("  execute_sql(user_input)  # Type checker error!")
    print("\nValid usage:")
    execute_sql("SELECT * FROM users WHERE id = 1")
    print("✓ Query executed (literal string passed)")


def demo_typeddict():
    """Interactive demonstration of Required/NotRequired."""
    print("\n" + "=" * 70)
    print("PEP 655: Required/NotRequired in TypedDict")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0655/")
    print("\nRequired and NotRequired mark which TypedDict fields are mandatory.")
    
    while True:
        print("\n--- TypedDict Demo ---")
        print("Create a movie (required: title, director; optional: year, rating)")
        
        title = input("Title: ").strip()
        director = input("Director: ").strip()
        
        year_str = input("Year (optional, press Enter to skip): ").strip()
        rating_str = input("Rating (optional, press Enter to skip): ").strip()
        
        movie: Movie = {
            "title": title,
            "director": director,
        }
        
        if year_str:
            try:
                movie["year"] = int(year_str)
            except ValueError:
                print("Invalid year, skipping...")
        
        if rating_str:
            try:
                movie["rating"] = float(rating_str)
            except ValueError:
                print("Invalid rating, skipping...")
        
        print(f"\n✓ Movie created: {movie}")
        print("Note: title and director are required, year and rating are optional")
        
        if input("\nCreate another? (y/n): ").lower() != 'y':
            break


def demo_task_groups():
    """Interactive demonstration of task groups."""
    print("\n" + "=" * 70)
    print("Task Groups in asyncio")
    print("=" * 70)
    print("Documentation: https://docs.python.org/3.11/whatsnew/3.11.html#task-groups")
    print("\nTask groups ensure all tasks complete or are cancelled together.")
    
    print("\n--- Task Groups Demo ---")
    print("Running async tasks in a task group...")
    input("Press Enter to continue...")
    
    asyncio.run(demonstrate_task_groups())


def run_all_demos():
    """Run all demonstrations automatically."""
    print("\n" + "=" * 70)
    print("Running All Demonstrations")
    print("=" * 70)
    
    print("\n1. Exception Groups and except* (PEP 654)")
    print("-" * 70)
    demonstrate_exception_groups()
    
    print("\n2. Fine-Grained Error Locations (PEP 657)")
    print("-" * 70)
    demonstrate_fine_grained_errors()
    
    print("\n3. Self Type (PEP 673)")
    print("-" * 70)
    builder = Builder()
    result = builder.add(5).multiply(3).add(10)
    print(f"Builder value after chaining: {result.value}")
    
    print("\n4. tomllib Module (PEP 680)")
    print("-" * 70)
    demonstrate_tomllib()
    
    print("\n5. Variadic Generics (PEP 646)")
    print("-" * 70)
    arr = Array(1, "hello", 3.14)
    print(f"Array values: {arr.values}")
    print(f"First element: {arr.get(0)}")
    
    print("\n6. LiteralString (PEP 675)")
    print("-" * 70)
    execute_sql("SELECT * FROM users WHERE id = 1")
    print("LiteralString ensures type safety for SQL queries")
    
    print("\n7. Required/NotRequired in TypedDict (PEP 655)")
    print("-" * 70)
    movie: Movie = {
        "title": "Inception",
        "director": "Christopher Nolan",
    }
    print(f"Movie: {movie}")
    
    print("\n8. Task Groups in asyncio")
    print("-" * 70)
    asyncio.run(demonstrate_task_groups())
    
    print("\n" + "=" * 70)
    print("All demonstrations complete!")
    print("=" * 70)


def main_menu():
    """Display main menu and handle user selection."""
    while True:
        print("\n" + "=" * 70)
        print("Python 3.11.0 to 3.11.14 Feature Demonstrations")
        print("=" * 70)
        print("\nSelect a feature to explore:")
        print("  [1] Exception Groups and except* (PEP 654)")
        print("  [2] Fine-Grained Error Locations (PEP 657)")
        print("  [3] Self Type (PEP 673)")
        print("  [4] tomllib Module (PEP 680)")
        print("  [5] Variadic Generics (PEP 646)")
        print("  [6] LiteralString (PEP 675)")
        print("  [7] Required/NotRequired in TypedDict (PEP 655)")
        print("  [8] Task Groups in asyncio")
        print("  [9] Run All Demos")
        print("  [0] Exit")
        
        choice = input("\nEnter your choice (0-9): ").strip()
        
        if choice == "1":
            demo_exception_groups()
        elif choice == "2":
            demo_fine_grained_errors()
        elif choice == "3":
            demo_self_type()
        elif choice == "4":
            demo_tomllib()
        elif choice == "5":
            demo_variadic_generics()
        elif choice == "6":
            demo_literal_string()
        elif choice == "7":
            demo_typeddict()
        elif choice == "8":
            demo_task_groups()
        elif choice == "9":
            run_all_demos()
            input("\nPress Enter to return to menu...")
        elif choice == "0":
            print("\nThank you for exploring Python 3.11 features!")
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

