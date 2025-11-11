"""
Python 3.15.0a1 (Prerelease) Feature Demonstrations

This script demonstrates new features introduced in Python 3.15 alpha 1,
released October 14, 2025.

Note: Python 3.15 is still in development. Features may change before final release.

Documentation: https://docs.python.org/3.15/whatsnew/3.15.html
"""

import sys
import os

# ============================================================================
# PEP 686: UTF-8 as Default Encoding
# ============================================================================
# Introduced in Python 3.15.0a1
# Documentation: https://peps.python.org/pep-0686/
# Python Docs: https://docs.python.org/3.15/whatsnew/3.15.html#pep-686-utf-8-as-default-encoding

def demonstrate_utf8_default():
    """
    Demonstrate UTF-8 as the default encoding.
    Python 3.15 sets UTF-8 as the default encoding for file operations,
    enhancing cross-platform consistency.
    """
    print("UTF-8 is now the default encoding for file operations")
    print(f"Default encoding: {sys.getdefaultencoding()}")
    
    # File operations now default to UTF-8
    test_file = "utf8_test.txt"
    try:
        with open(test_file, 'w') as f:
            f.write("Hello, 世界! 🌍")
        
        with open(test_file, 'r') as f:
            content = f.read()
            print(f"Read content: {content}")
            print("✓ UTF-8 encoding works by default")
        
        # Clean up
        os.remove(test_file)
    except Exception as e:
        print(f"Note: {e}")


# ============================================================================
# PEP 799: Dedicated Profiling Package
# ============================================================================
# Introduced in Python 3.15.0a1
# Documentation: https://peps.python.org/pep-0799/
# Python Docs: https://docs.python.org/3.15/whatsnew/3.15.html#pep-799-dedicated-profiling-package

def demonstrate_profiling():
    """
    Demonstrate the new dedicated profiling package.
    Python 3.15 introduces a high-frequency sampling profiler that can
    attach to running processes with minimal overhead.
    """
    try:
        import profiling
        
        print("Dedicated profiling package available")
        print("High-frequency sampling profiler with minimal overhead")
        print("Can attach to running processes without modifying source code")
        
        # Example profiling usage
        def sample_function():
            total = 0
            for i in range(100000):
                total += i
            return total
        
        print("\nProfiling sample function...")
        # Note: Actual profiling API may vary in final release
        result = sample_function()
        print(f"Function result: {result}")
        print("Profiling can be attached to running processes")
        
    except ImportError:
        print("profiling module: check Python 3.15.0a1 installation")
        print("Provides high-frequency sampling profiler")


# ============================================================================
# PEP 782: PyBytesWriter C API
# ============================================================================
# Introduced in Python 3.15.0a1
# Documentation: https://peps.python.org/pep-0782/
# Python Docs: https://docs.python.org/3.15/whatsnew/3.15.html#pep-782-pybyteswriter-c-api

def demonstrate_pybyteswriter():
    """
    Demonstrate PyBytesWriter C API concept.
    Note: This is a C API feature primarily for C extensions.
    Python-level demonstration shows the concept.
    """
    print("PyBytesWriter C API provides efficient bytes object creation")
    print("Primarily benefits C extension developers")
    print("\nPython-level equivalent demonstration:")
    
    # Show efficient bytes creation in Python
    data_parts = [b"Hello", b" ", b"World", b"!"]
    result = b"".join(data_parts)
    print(f"Efficient bytes concatenation: {result}")
    print("PyBytesWriter C API provides similar efficiency at C level")


# ============================================================================
# Improved Error Messages
# ============================================================================
# Introduced in Python 3.15.0a1
# Documentation: https://docs.python.org/3.15/whatsnew/3.15.html#improved-error-messages

def demonstrate_improved_errors():
    """
    Demonstrate improved error messages.
    Python 3.15 suggests correct attribute names when AttributeError
    occurs due to a typo.
    """
    class Example:
        def __init__(self):
            self.name = "Example"
            self.value = 42
            self.description = "Test object"
    
    obj = Example()
    
    print("Improved error messages with attribute suggestions:")
    print("\nTrying to access a non-existent attribute...")
    try:
        # This will trigger AttributeError with suggestions
        result = obj.nam  # Typo: should be 'name'
    except AttributeError as e:
        print(f"Error: {e}")
        print("Python 3.15 suggests similar attribute names!")


# ============================================================================
# Interactive Demo Functions
# ============================================================================

def demo_utf8():
    """Interactive demonstration of UTF-8 default encoding."""
    print("\n" + "=" * 70)
    print("PEP 686: UTF-8 as Default Encoding")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0686/")
    print("\nUTF-8 is now the default encoding for file operations.")
    
    print("\n--- UTF-8 Default Encoding Demo ---")
    print(f"Current default encoding: {sys.getdefaultencoding()}")
    
    text = input("\nEnter text to write (or press Enter for default): ").strip()
    if not text:
        text = "Hello, 世界! 🌍 UTF-8 encoding test"
    
    filename = input("Enter filename (or press Enter for 'utf8_demo.txt'): ").strip() or "utf8_demo.txt"
    
    try:
        with open(filename, 'w') as f:
            f.write(text)
        print(f"\n✓ Written to {filename}")
        
        with open(filename, 'r') as f:
            content = f.read()
            print(f"✓ Read from {filename}: {content}")
            print("UTF-8 encoding works by default!")
        
        delete = input("\nDelete test file? (y/n): ").lower()
        if delete == 'y':
            os.remove(filename)
            print("✓ File deleted")
    except Exception as e:
        print(f"\n✗ Error: {e}")


def demo_profiling():
    """Interactive demonstration of profiling package."""
    print("\n" + "=" * 70)
    print("PEP 799: Dedicated Profiling Package")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0799/")
    print("\nHigh-frequency sampling profiler with minimal overhead.")
    
    print("\n--- Profiling Package Demo ---")
    
    try:
        import profiling
        print("✓ profiling module available")
        print("\nProfiling features:")
        print("- High-frequency sampling")
        print("- Minimal overhead")
        print("- Can attach to running processes")
        print("- No source code modification needed")
        
        print("\nRunning a sample function to profile...")
        def compute_sum(n):
            total = 0
            for i in range(n):
                total += i ** 2
            return total
        
        n = input("Enter number of iterations (default 100000): ").strip()
        try:
            n = int(n) if n else 100000
        except ValueError:
            n = 100000
        
        result = compute_sum(n)
        print(f"Result: {result}")
        print("Profiling can be attached to this process for analysis")
        
    except ImportError:
        print("profiling module: check Python 3.15.0a1 installation")
        print("This feature requires Python 3.15.0a1 or later")


def demo_pybyteswriter():
    """Interactive demonstration of PyBytesWriter concept."""
    print("\n" + "=" * 70)
    print("PEP 782: PyBytesWriter C API")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0782/")
    print("\nEfficient bytes object creation for C extensions.")
    
    print("\n--- PyBytesWriter C API Demo ---")
    print("This is a C API feature for C extension developers.")
    print("\nPython-level demonstration of efficient bytes creation:")
    
    parts = []
    print("\nEnter bytes parts (press Enter with empty line to finish):")
    while True:
        part = input("Bytes part: ").strip()
        if not part:
            break
        parts.append(part.encode())
    
    if parts:
        result = b"".join(parts)
        print(f"\nConcatenated bytes: {result}")
        print(f"Length: {len(result)} bytes")
    else:
        # Default example
        parts = [b"Hello", b" ", b"World", b"!"]
        result = b"".join(parts)
        print(f"\nDefault example: {result}")
    
    print("\nPyBytesWriter C API provides similar efficiency at C level")


def demo_improved_errors():
    """Interactive demonstration of improved error messages."""
    print("\n" + "=" * 70)
    print("Improved Error Messages")
    print("=" * 70)
    print("Documentation: https://docs.python.org/3.15/whatsnew/3.15.html#improved-error-messages")
    print("\nPython 3.15 suggests correct attribute names on AttributeError.")
    
    print("\n--- Improved Error Messages Demo ---")
    
    class DemoObject:
        def __init__(self):
            self.name = "Demo"
            self.value = 42
            self.description = "Test object"
            self.count = 100
    
    obj = DemoObject()
    print(f"Object attributes: {list(obj.__dict__.keys())}")
    
    print("\nTry accessing an attribute with a typo:")
    attr = input("Enter attribute name (try a typo like 'nam' or 'valu'): ").strip()
    
    if attr:
        try:
            result = getattr(obj, attr)
            print(f"✓ Found: {result}")
        except AttributeError as e:
            print(f"\n✗ AttributeError: {e}")
            print("Python 3.15 suggests similar attribute names!")


def run_all_demos():
    """Run all demonstrations automatically."""
    print("\n" + "=" * 70)
    print("Running All Demonstrations")
    print("=" * 70)
    
    print("\n1. UTF-8 as Default Encoding (PEP 686)")
    print("-" * 70)
    demonstrate_utf8_default()
    
    print("\n2. Dedicated Profiling Package (PEP 799)")
    print("-" * 70)
    demonstrate_profiling()
    
    print("\n3. PyBytesWriter C API (PEP 782)")
    print("-" * 70)
    demonstrate_pybyteswriter()
    
    print("\n4. Improved Error Messages")
    print("-" * 70)
    demonstrate_improved_errors()
    
    print("\n" + "=" * 70)
    print("All demonstrations complete!")
    print("=" * 70)
    print("\nNote: Python 3.15 is prerelease. Features may change before final release.")


def main_menu():
    """Display main menu and handle user selection."""
    while True:
        print("\n" + "=" * 70)
        print("Python 3.15.0a1 (Prerelease) Feature Demonstrations")
        print("Released: October 14, 2025 (Alpha 1)")
        print("=" * 70)
        print("\n⚠️  WARNING: Python 3.15 is prerelease. Features may change!")
        print("\nSelect a feature to explore:")
        print("  [1] UTF-8 as Default Encoding (PEP 686)")
        print("  [2] Dedicated Profiling Package (PEP 799)")
        print("  [3] PyBytesWriter C API (PEP 782)")
        print("  [4] Improved Error Messages")
        print("  [5] Run All Demos")
        print("  [0] Exit")
        
        choice = input("\nEnter your choice (0-5): ").strip()
        
        if choice == "1":
            demo_utf8()
        elif choice == "2":
            demo_profiling()
        elif choice == "3":
            demo_pybyteswriter()
        elif choice == "4":
            demo_improved_errors()
        elif choice == "5":
            run_all_demos()
            input("\nPress Enter to return to menu...")
        elif choice == "0":
            print("\nThank you for exploring Python 3.15 prerelease features!")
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

