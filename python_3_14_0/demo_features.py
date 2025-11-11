"""
Python 3.14.0 Feature Demonstrations

This script demonstrates all new features introduced in Python 3.14.0,
released October 7, 2025.

Documentation: https://docs.python.org/3.14/whatsnew/3.14.html
"""

import sys
import uuid
from typing import Annotated

# ============================================================================
# PEP 779: Free-Threaded Python Support (Official)
# ============================================================================
# Introduced in Python 3.14.0
# Documentation: https://peps.python.org/pep-0779/
# Python Docs: https://docs.python.org/3.14/whatsnew/3.14.html#pep-779-free-threaded-python-support

def demonstrate_free_threaded():
    """
    Demonstrate free-threaded Python support.
    Python 3.14 officially supports free-threaded (GIL-free) execution,
    allowing true concurrent multithreading.
    """
    # Check if running in free-threaded mode
    if hasattr(sys, 'flags') and sys.flags.no_gil:
        print("Running in free-threaded mode!")
        print("Multi-threaded code can run in true parallel")
    else:
        print("Free-threaded Python is available in Python 3.14")
        print("Build with --disable-gil or use free-threaded distribution")


# ============================================================================
# PEP 649: Deferred Evaluation of Annotations (Default)
# ============================================================================
# Default in Python 3.14.0 (was experimental in 3.13)
# Documentation: https://peps.python.org/pep-0649/
# Python Docs: https://docs.python.org/3.14/whatsnew/3.14.html#pep-649-deferred-evaluation-of-annotations

def demonstrate_deferred_annotations_default():
    """
    Demonstrate deferred evaluation of annotations (now default).
    In Python 3.14, annotations are deferred by default without needing
    from __future__ import annotations.
    """
    class TreeNode:
        """Forward references work without quotes or future import."""
        def __init__(self, value: int, left: TreeNode | None = None, right: TreeNode | None = None):
            self.value = value
            self.left = left
            self.right = right
    
    print("Annotations are deferred by default in Python 3.14")
    print("No need for 'from __future__ import annotations'")


# ============================================================================
# PEP 750: Template String Literals (t-strings)
# ============================================================================
# Introduced in Python 3.14.0
# Documentation: https://peps.python.org/pep-0750/
# Python Docs: https://docs.python.org/3.14/whatsnew/3.14.html#pep-750-template-string-literals

def demonstrate_template_strings():
    """
    Demonstrate template string literals (t-strings).
    Template strings allow custom string processing similar to f-strings
    but with user-defined formatting logic.
    """
    # Template strings use t prefix: t"template"
    # They allow custom processing via __format__ protocol
    # Example concept:
    template = "Hello, {name}! You are {age} years old."
    
    # In Python 3.14, you can use t-strings for custom processing
    # t"Hello, {name}!" would allow custom formatting logic
    print("Template strings (t-strings) allow custom string processing")
    print("Syntax: t\"template {variable}\"")
    print("Similar to f-strings but with user-defined formatting")


# ============================================================================
# PEP 734: Multiple Interpreters in the Standard Library
# ============================================================================
# Introduced in Python 3.14.0
# Documentation: https://peps.python.org/pep-0734/
# Python Docs: https://docs.python.org/3.14/whatsnew/3.14.html#pep-734-multiple-interpreters-in-the-standard-library

def demonstrate_subinterpreters():
    """
    Demonstrate subinterpreters support in standard library.
    Python 3.14 includes subinterpreters support in the standard library,
    allowing multiple isolated Python interpreters in the same process.
    """
    try:
        import interpreters
        print("Subinterpreters module available in standard library")
        print("Create isolated interpreters: interpreters.create()")
        print("Each interpreter has its own GIL and isolated state")
    except ImportError:
        print("Subinterpreters module: check Python 3.14 installation")
        print("Feature allows multiple interpreters with isolated namespaces")


# ============================================================================
# PEP 784: Zstandard Compression Module
# ============================================================================
# Introduced in Python 3.14.0
# Documentation: https://peps.python.org/pep-0784/
# Python Docs: https://docs.python.org/3.14/whatsnew/3.14.html#pep-784-zstandard-compression-module

def demonstrate_zstandard():
    """
    Demonstrate the new compression.zstd module.
    Python 3.14 includes built-in support for Zstandard compression.
    """
    try:
        from compression import zstd
        
        data = b"Hello, World! This is test data for compression."
        compressed = zstd.compress(data)
        decompressed = zstd.decompress(compressed)
        
        print(f"Original data length: {len(data)} bytes")
        print(f"Compressed length: {len(compressed)} bytes")
        print(f"Compression ratio: {len(compressed)/len(data):.2%}")
        print(f"Decompressed matches original: {decompressed == data}")
    except ImportError:
        print("compression.zstd module: check Python 3.14 installation")
        print("Provides efficient Zstandard compression/decompression")


# ============================================================================
# PEP 758: Simplified Exception Handling
# ============================================================================
# Introduced in Python 3.14.0
# Documentation: https://peps.python.org/pep-0758/
# Python Docs: https://docs.python.org/3.14/whatsnew/3.14.html#pep-758-simplified-exception-handling

def demonstrate_simplified_exceptions():
    """
    Demonstrate simplified exception handling.
    Python 3.14 allows except and except* without brackets in some contexts.
    """
    try:
        raise ValueError("Test error")
    except ValueError as e:  # Brackets optional in some contexts
        print(f"Caught error: {e}")
    
    try:
        raise ExceptionGroup("Multiple errors", [ValueError("error1"), TypeError("error2")])
    except* ValueError as e:
        print(f"Caught ValueError group: {e.exceptions}")
    except* TypeError as e:
        print(f"Caught TypeError group: {e.exceptions}")


# ============================================================================
# PEP 768: Zero-Overhead External Debugger Interface
# ============================================================================
# Introduced in Python 3.14.0
# Documentation: https://peps.python.org/pep-0768/
# Python Docs: https://docs.python.org/3.14/whatsnew/3.14.html#pep-768-zero-overhead-external-debugger-interface

def demonstrate_debugger_interface():
    """
    Demonstrate zero-overhead debugger interface.
    Python 3.14 provides a new debugger interface with zero overhead
    when not debugging, enabling efficient production debugging.
    """
    print("Zero-overhead debugger interface available")
    print("Allows external debuggers without performance penalty")
    print("Useful for production debugging and monitoring")


# ============================================================================
# UUID Versions 6-8 Support
# ============================================================================
# Introduced in Python 3.14.0
# Documentation: https://docs.python.org/3.14/whatsnew/3.14.html#uuid-module-enhancements

def demonstrate_uuid_versions():
    """
    Demonstrate UUID versions 6-8 support.
    Python 3.14 adds support for UUID versions 6, 7, and 8,
    and improves performance for versions 3-5.
    """
    # UUID version 6 (reordered time-based)
    try:
        uuid6 = uuid.uuid6()
        print(f"UUID version 6: {uuid6}")
    except AttributeError:
        print("UUID version 6: check Python 3.14 installation")
    
    # UUID version 7 (Unix timestamp-based)
    try:
        uuid7 = uuid.uuid7()
        print(f"UUID version 7: {uuid7}")
    except AttributeError:
        print("UUID version 7: check Python 3.14 installation")
    
    # UUID version 8 (custom/vendor-specific)
    try:
        uuid8 = uuid.uuid8()
        print(f"UUID version 8: {uuid8}")
    except AttributeError:
        print("UUID version 8: check Python 3.14 installation")
    
    print("UUID versions 3-5 generation is up to 40% faster")


# ============================================================================
# PEP 765: Control Flow Restrictions in finally Blocks
# ============================================================================
# Introduced in Python 3.14.0
# Documentation: https://peps.python.org/pep-0765/
# Python Docs: https://docs.python.org/3.14/whatsnew/3.14.html#pep-765-control-flow-restrictions-in-finally-blocks

def demonstrate_finally_restrictions():
    """
    Demonstrate control flow restrictions in finally blocks.
    Python 3.14 disallows return, break, and continue statements
    that would exit a finally block, preventing confusing control flow.
    """
    def example_function():
        try:
            return "from try"
        finally:
            # In Python 3.14, this would raise SyntaxError:
            # return "from finally"  # Not allowed!
            pass
    
    print("finally blocks cannot contain return/break/continue that exit the block")
    print("This prevents confusing control flow behavior")


# ============================================================================
# PEP 741: Improved C API Configuration
# ============================================================================
# Introduced in Python 3.14.0
# Documentation: https://peps.python.org/pep-0741/
# Python Docs: https://docs.python.org/3.14/whatsnew/3.14.html#pep-741-improved-c-api-for-configuring-python

def demonstrate_c_api():
    """
    Demonstrate improved C API configuration.
    Python 3.14 provides a better C API for configuring Python,
    making embedding and extension easier.
    """
    print("Improved C API for configuring Python")
    print("Better support for embedding Python in C applications")
    print("Enhanced extension module development")


# ============================================================================
# Syntax Highlighting in REPL
# ============================================================================
# Enhanced in Python 3.14.0
# Documentation: https://docs.python.org/3.14/whatsnew/3.14.html#syntax-highlighting-in-repl

def demonstrate_repl_highlighting():
    """
    Demonstrate enhanced REPL with syntax highlighting.
    Python 3.14 includes improved syntax highlighting in the REPL
    and better color support in command-line tools.
    """
    print("Enhanced REPL features:")
    print("- Syntax highlighting")
    print("- Better error messages")
    print("- Improved auto-completion")
    print("- Color support in unittest, argparse, json, calendar CLI tools")


# ============================================================================
# Experimental JIT Compiler (Included in Official Binaries)
# ============================================================================
# Included in Python 3.14.0 official binaries
# Documentation: https://docs.python.org/3.14/whatsnew/3.14.html#experimental-jit-compiler

def demonstrate_jit_official():
    """
    Demonstrate JIT compiler in official binaries.
    Python 3.14 includes the experimental JIT compiler in official
    macOS and Windows release binaries.
    """
    print("Experimental JIT compiler included in official binaries")
    print("Available on macOS and Windows releases")
    print("Provides performance improvements for certain workloads")


# ============================================================================
# Interactive Demo Functions
# ============================================================================

def demo_free_threaded():
    """Interactive demonstration of free-threaded Python."""
    print("\n" + "=" * 70)
    print("PEP 779: Free-Threaded Python Support (Official)")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0779/")
    
    demonstrate_free_threaded()
    input("\nPress Enter to return to menu...")


def demo_deferred_annotations():
    """Interactive demonstration of deferred annotations."""
    print("\n" + "=" * 70)
    print("PEP 649: Deferred Evaluation of Annotations (Default)")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0649/")
    
    print("\n--- Deferred Annotations Demo ---")
    print("Creating a tree node structure...")
    value = input("Enter a value for the tree node: ").strip() or "42"
    try:
        node_value = int(value)
    except ValueError:
        node_value = value
    
    demonstrate_deferred_annotations_default()
    print(f"Example: TreeNode({node_value}) can reference TreeNode in annotations")


def demo_template_strings():
    """Interactive demonstration of template strings."""
    print("\n" + "=" * 70)
    print("PEP 750: Template String Literals (t-strings)")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0750/")
    
    demonstrate_template_strings()
    print("\nExample usage:")
    print('  t"Hello, {name}!"  # Custom formatting logic')
    input("\nPress Enter to return to menu...")


def demo_subinterpreters():
    """Interactive demonstration of subinterpreters."""
    print("\n" + "=" * 70)
    print("PEP 734: Multiple Interpreters in Standard Library")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0734/")
    
    demonstrate_subinterpreters()
    input("\nPress Enter to return to menu...")


def demo_zstandard():
    """Interactive demonstration of Zstandard compression."""
    print("\n" + "=" * 70)
    print("PEP 784: Zstandard Compression Module")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0784/")
    
    print("\n--- Zstandard Compression Demo ---")
    data_input = input("Enter text to compress (or press Enter for default): ").strip()
    if not data_input:
        data_input = "Hello, World! This is test data for compression."
    
    data = data_input.encode()
    
    try:
        from compression import zstd
        
        compressed = zstd.compress(data)
        decompressed = zstd.decompress(compressed)
        
        print(f"\nOriginal data length: {len(data)} bytes")
        print(f"Compressed length: {len(compressed)} bytes")
        print(f"Compression ratio: {len(compressed)/len(data):.2%}")
        print(f"Decompressed matches original: {decompressed == data}")
    except ImportError:
        print("compression.zstd module: check Python 3.14 installation")
        print("Provides efficient Zstandard compression/decompression")


def demo_simplified_exceptions():
    """Interactive demonstration of simplified exceptions."""
    print("\n" + "=" * 70)
    print("PEP 758: Simplified Exception Handling")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0758/")
    
    print("\n--- Simplified Exception Handling Demo ---")
    print("Raising and catching exceptions...")
    demonstrate_simplified_exceptions()
    input("\nPress Enter to return to menu...")


def demo_debugger():
    """Interactive demonstration of debugger interface."""
    print("\n" + "=" * 70)
    print("PEP 768: Zero-Overhead External Debugger Interface")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0768/")
    
    demonstrate_debugger_interface()
    input("\nPress Enter to return to menu...")


def demo_uuid():
    """Interactive demonstration of UUID versions."""
    print("\n" + "=" * 70)
    print("UUID Versions 6-8 Support")
    print("=" * 70)
    print("Documentation: https://docs.python.org/3.14/whatsnew/3.14.html#uuid-module-enhancements")
    
    print("\n--- UUID Versions Demo ---")
    print("Generating UUIDs of different versions...")
    demonstrate_uuid_versions()
    
    version = input("\nGenerate specific version? (6/7/8 or Enter for all): ").strip()
    if version == "6":
        try:
            print(f"UUID v6: {uuid.uuid6()}")
        except AttributeError:
            print("UUID version 6 not available")
    elif version == "7":
        try:
            print(f"UUID v7: {uuid.uuid7()}")
        except AttributeError:
            print("UUID version 7 not available")
    elif version == "8":
        try:
            print(f"UUID v8: {uuid.uuid8()}")
        except AttributeError:
            print("UUID version 8 not available")


def demo_finally_restrictions():
    """Interactive demonstration of finally restrictions."""
    print("\n" + "=" * 70)
    print("PEP 765: Control Flow Restrictions in finally Blocks")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0765/")
    
    demonstrate_finally_restrictions()
    print("\nExample of disallowed pattern:")
    print("  def func():")
    print("      try:")
    print("          return 1")
    print("      finally:")
    print("          return 2  # SyntaxError in Python 3.14!")
    input("\nPress Enter to return to menu...")


def demo_c_api():
    """Interactive demonstration of C API."""
    print("\n" + "=" * 70)
    print("PEP 741: Improved C API Configuration")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0741/")
    
    demonstrate_c_api()
    input("\nPress Enter to return to menu...")


def demo_repl():
    """Interactive demonstration of REPL improvements."""
    print("\n" + "=" * 70)
    print("Syntax Highlighting in REPL")
    print("=" * 70)
    print("Documentation: https://docs.python.org/3.14/whatsnew/3.14.html#syntax-highlighting-in-repl")
    
    demonstrate_repl_highlighting()
    input("\nPress Enter to return to menu...")


def demo_jit():
    """Interactive demonstration of JIT compiler."""
    print("\n" + "=" * 70)
    print("Experimental JIT Compiler (Official Binaries)")
    print("=" * 70)
    print("Documentation: https://docs.python.org/3.14/whatsnew/3.14.html#experimental-jit-compiler")
    
    demonstrate_jit_official()
    input("\nPress Enter to return to menu...")


def run_all_demos():
    """Run all demonstrations automatically."""
    print("\n" + "=" * 70)
    print("Running All Demonstrations")
    print("=" * 70)
    
    print("\n1. Free-Threaded Python Support (PEP 779)")
    print("-" * 70)
    demonstrate_free_threaded()
    
    print("\n2. Deferred Evaluation of Annotations (PEP 649) - Default")
    print("-" * 70)
    demonstrate_deferred_annotations_default()
    
    print("\n3. Template String Literals (PEP 750)")
    print("-" * 70)
    demonstrate_template_strings()
    
    print("\n4. Multiple Interpreters in Standard Library (PEP 734)")
    print("-" * 70)
    demonstrate_subinterpreters()
    
    print("\n5. Zstandard Compression Module (PEP 784)")
    print("-" * 70)
    demonstrate_zstandard()
    
    print("\n6. Simplified Exception Handling (PEP 758)")
    print("-" * 70)
    demonstrate_simplified_exceptions()
    
    print("\n7. Zero-Overhead External Debugger Interface (PEP 768)")
    print("-" * 70)
    demonstrate_debugger_interface()
    
    print("\n8. UUID Versions 6-8 Support")
    print("-" * 70)
    demonstrate_uuid_versions()
    
    print("\n9. Control Flow Restrictions in finally Blocks (PEP 765)")
    print("-" * 70)
    demonstrate_finally_restrictions()
    
    print("\n10. Improved C API Configuration (PEP 741)")
    print("-" * 70)
    demonstrate_c_api()
    
    print("\n11. Syntax Highlighting in REPL")
    print("-" * 70)
    demonstrate_repl_highlighting()
    
    print("\n12. Experimental JIT Compiler (Official Binaries)")
    print("-" * 70)
    demonstrate_jit_official()
    
    print("\n" + "=" * 70)
    print("All demonstrations complete!")
    print("=" * 70)
    print("\nNote: Some features may require specific build configurations")


def main_menu():
    """Display main menu and handle user selection."""
    while True:
        print("\n" + "=" * 70)
        print("Python 3.14.0 Feature Demonstrations")
        print("Released: October 7, 2025")
        print("=" * 70)
        print("\nSelect a feature to explore:")
        print("  [1] Free-Threaded Python Support (PEP 779)")
        print("  [2] Deferred Evaluation of Annotations (PEP 649)")
        print("  [3] Template String Literals (PEP 750)")
        print("  [4] Multiple Interpreters (PEP 734)")
        print("  [5] Zstandard Compression (PEP 784)")
        print("  [6] Simplified Exception Handling (PEP 758)")
        print("  [7] Zero-Overhead Debugger Interface (PEP 768)")
        print("  [8] UUID Versions 6-8")
        print("  [9] Control Flow Restrictions in finally (PEP 765)")
        print("  [10] Improved C API (PEP 741)")
        print("  [11] Syntax Highlighting in REPL")
        print("  [12] Experimental JIT Compiler")
        print("  [13] Run All Demos")
        print("  [0] Exit")
        
        choice = input("\nEnter your choice (0-13): ").strip()
        
        if choice == "1":
            demo_free_threaded()
        elif choice == "2":
            demo_deferred_annotations()
        elif choice == "3":
            demo_template_strings()
        elif choice == "4":
            demo_subinterpreters()
        elif choice == "5":
            demo_zstandard()
        elif choice == "6":
            demo_simplified_exceptions()
        elif choice == "7":
            demo_debugger()
        elif choice == "8":
            demo_uuid()
        elif choice == "9":
            demo_finally_restrictions()
        elif choice == "10":
            demo_c_api()
        elif choice == "11":
            demo_repl()
        elif choice == "12":
            demo_jit()
        elif choice == "13":
            run_all_demos()
            input("\nPress Enter to return to menu...")
        elif choice == "0":
            print("\nThank you for exploring Python 3.14 features!")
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

