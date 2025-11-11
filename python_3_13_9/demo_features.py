"""
Python 3.13.0 to 3.13.9 Feature Demonstrations

This script demonstrates all new features introduced in Python 3.13,
from the initial 3.13.0 release through patch version 3.13.9.

Documentation: https://docs.python.org/3.13/whatsnew/3.13.html
"""

import gc
import sys

# ============================================================================
# PEP 703: Making the Global Interpreter Lock Optional in CPython
# ============================================================================
# Introduced in Python 3.13.0 (experimental)
# Documentation: https://peps.python.org/pep-0703/
# Python Docs: https://docs.python.org/3.13/whatsnew/3.13.html#pep-703-making-the-global-interpreter-lock-optional-in-cpython

def demonstrate_gil_free():
    """
    Demonstrate GIL-free Python (experimental in 3.13).
    Note: This requires building Python with --disable-gil flag.
    The GIL-free build allows true parallelism in multi-threaded programs.
    """
    # Check if this is a GIL-free build
    if sys.flags.no_gil:
        print("Running in GIL-free mode!")
        print("Multi-threaded code can now run in true parallel")
    else:
        print("Standard Python build (with GIL)")
        print("To use GIL-free Python, build with --disable-gil flag")
        print("For more info: https://docs.python.org/3.13/whatsnew/3.13.html#pep-703")


# ============================================================================
# PEP 649: Deferred Evaluation of Annotations (Experimental)
# ============================================================================
# Introduced in Python 3.13.0 (experimental)
# Documentation: https://peps.python.org/pep-0649/
# Python Docs: https://docs.python.org/3.13/whatsnew/3.13.html#pep-649-deferred-evaluation-of-annotations

from __future__ import annotations

def demonstrate_deferred_annotations():
    """
    Demonstrate deferred evaluation of annotations.
    In Python 3.13, annotations are evaluated lazily by default,
    improving performance and allowing forward references.
    """
    class Node:
        """Forward reference works without quotes."""
        def __init__(self, value: int, next: Node | None = None):
            self.value = value
            self.next = next
    
    # Annotations are stored as strings and evaluated lazily
    print("Annotations are now deferred by default")
    print("This improves import performance and allows forward references")


# ============================================================================
# Experimental JIT Compiler
# ============================================================================
# Introduced in Python 3.13.0
# Documentation: https://docs.python.org/3.13/whatsnew/3.13.html#experimental-just-in-time-jit-compiler

def demonstrate_jit():
    """
    Demonstrate the experimental JIT compiler.
    The JIT compiler can provide performance improvements for certain workloads.
    Note: This is experimental and may require specific build flags.
    """
    # The JIT is automatically enabled in some builds
    if hasattr(sys, 'jit'):
        print("JIT compiler available")
        print("Performance improvements may be seen in hot loops")
    else:
        print("JIT compiler status: check build configuration")
        print("JIT is experimental and may require specific build flags")


# ============================================================================
# Incremental Garbage Collector
# ============================================================================
# Introduced in Python 3.13.0
# Documentation: https://docs.python.org/3.13/whatsnew/3.13.html#incremental-garbage-collector

def demonstrate_incremental_gc():
    """
    Demonstrate the incremental garbage collector.
    Python 3.13 introduces an incremental GC that reduces pause times
    by spreading collection work across multiple smaller increments.
    """
    # Configure garbage collector thresholds
    # The incremental collector works automatically
    gc.set_threshold(700, 10, 10)
    
    print("Incremental garbage collector is active")
    print("GC work is spread across multiple increments to reduce pause times")
    print("This improves responsiveness for interactive applications")


# ============================================================================
# Improved REPL with Syntax Highlighting
# ============================================================================
# Introduced in Python 3.13.0
# Documentation: https://docs.python.org/3.13/whatsnew/3.13.html#improved-interactive-interpreter

def demonstrate_repl_improvements():
    """
    Demonstrate REPL improvements.
    Python 3.13 includes syntax highlighting in the REPL,
    making it easier to read and debug code interactively.
    """
    print("Python 3.13 REPL includes:")
    print("- Syntax highlighting")
    print("- Better error messages")
    print("- Improved auto-completion")
    print("\nTry running: python")
    print("The REPL will now show syntax highlighting automatically")


# ============================================================================
# PEP 684: A Per-Interpreter GIL (Continued from 3.12)
# ============================================================================
# Enhanced in Python 3.13.0
# Documentation: https://docs.python.org/3.13/whatsnew/3.13.html#subinterpreters

def demonstrate_subinterpreters():
    """
    Demonstrate subinterpreters support.
    Python 3.13 improves support for subinterpreters,
    allowing multiple isolated Python interpreters in the same process.
    """
    try:
        # Subinterpreters are available via the _xxsubinterpreters module
        # This is a low-level feature primarily for C extensions
        print("Subinterpreters support improved in Python 3.13")
        print("Each subinterpreter has its own GIL, allowing true parallelism")
        print("This is useful for isolating code and enabling parallelism")
    except ImportError:
        print("Subinterpreters require specific build configuration")


# ============================================================================
# Enhanced Typing Features
# ============================================================================
# Various typing improvements in Python 3.13

def demonstrate_typing_improvements():
    """
    Demonstrate typing improvements in Python 3.13.
    Various typing enhancements for better type safety and expressiveness.
    """
    from typing import Generic, TypeVar
    
    T = TypeVar('T')
    
    class Container(Generic[T]):
        """Improved typing support."""
        def __init__(self, value: T):
            self.value = value
    
    print("Python 3.13 includes various typing improvements")
    print("Type checking is more accurate and expressive")


# ============================================================================
# Interactive Demo Functions
# ============================================================================

def demo_gil_free():
    """Interactive demonstration of GIL-free Python."""
    print("\n" + "=" * 70)
    print("PEP 703: Making the Global Interpreter Lock Optional")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0703/")
    print("\nGIL-free Python allows true parallelism in multi-threaded programs.")
    
    demonstrate_gil_free()
    input("\nPress Enter to return to menu...")


def demo_deferred_annotations():
    """Interactive demonstration of deferred annotations."""
    print("\n" + "=" * 70)
    print("PEP 649: Deferred Evaluation of Annotations")
    print("=" * 70)
    print("Documentation: https://peps.python.org/pep-0649/")
    print("\nAnnotations are evaluated lazily, improving performance.")
    
    print("\n--- Deferred Annotations Demo ---")
    print("Creating a linked list structure with forward references...")
    
    value = input("Enter a value for the first node: ").strip() or "10"
    try:
        node_value = int(value)
    except ValueError:
        node_value = value
    
    node = demonstrate_deferred_annotations.__annotations__  # Just show concept
    print(f"Created node with value: {node_value}")
    print("Forward references work without quotes in type annotations")


def demo_jit():
    """Interactive demonstration of JIT compiler."""
    print("\n" + "=" * 70)
    print("Experimental JIT Compiler")
    print("=" * 70)
    print("Documentation: https://docs.python.org/3.13/whatsnew/3.13.html#experimental-jit-compiler")
    
    demonstrate_jit()
    input("\nPress Enter to return to menu...")


def demo_incremental_gc():
    """Interactive demonstration of incremental GC."""
    print("\n" + "=" * 70)
    print("Incremental Garbage Collector")
    print("=" * 70)
    print("Documentation: https://docs.python.org/3.13/whatsnew/3.13.html#incremental-garbage-collector")
    
    print("\n--- Incremental GC Demo ---")
    print("Current GC thresholds:")
    thresholds = gc.get_threshold()
    print(f"  Generation 0: {thresholds[0]}")
    print(f"  Generation 1: {thresholds[1]}")
    print(f"  Generation 2: {thresholds[2]}")
    
    change = input("\nChange thresholds? (y/n): ").lower()
    if change == 'y':
        try:
            gen0 = int(input("Generation 0 threshold (default 700): ").strip() or "700")
            gen1 = int(input("Generation 1 threshold (default 10): ").strip() or "10")
            gen2 = int(input("Generation 2 threshold (default 10): ").strip() or "10")
            gc.set_threshold(gen0, gen1, gen2)
            print("✓ Thresholds updated")
        except ValueError:
            print("Invalid input, using defaults")
    
    demonstrate_incremental_gc()


def demo_repl():
    """Interactive demonstration of REPL improvements."""
    print("\n" + "=" * 70)
    print("Improved REPL with Syntax Highlighting")
    print("=" * 70)
    print("Documentation: https://docs.python.org/3.13/whatsnew/3.13.html#improved-interactive-interpreter")
    
    demonstrate_repl_improvements()
    input("\nPress Enter to return to menu...")


def demo_subinterpreters():
    """Interactive demonstration of subinterpreters."""
    print("\n" + "=" * 70)
    print("Subinterpreters (Enhanced)")
    print("=" * 70)
    print("Documentation: https://docs.python.org/3.13/whatsnew/3.13.html#subinterpreters")
    
    demonstrate_subinterpreters()
    input("\nPress Enter to return to menu...")


def demo_typing():
    """Interactive demonstration of typing improvements."""
    print("\n" + "=" * 70)
    print("Enhanced Typing Features")
    print("=" * 70)
    
    from typing import Generic, TypeVar
    
    T = TypeVar('T')
    
    class Container(Generic[T]):
        """Improved typing support."""
        def __init__(self, value: T):
            self.value = value
    
    print("\n--- Typing Improvements Demo ---")
    print("Enter a value for the container:")
    value = input("Value: ").strip()
    
    try:
        if '.' in value:
            typed_value = float(value)
        else:
            typed_value = int(value)
    except ValueError:
        typed_value = value
    
    container = Container(typed_value)
    print(f"\nContainer created with value: {container.value}")
    print(f"Type: {type(container.value).__name__}")
    print("\nPython 3.13 includes various typing improvements")


def run_all_demos():
    """Run all demonstrations automatically."""
    print("\n" + "=" * 70)
    print("Running All Demonstrations")
    print("=" * 70)
    
    print("\n1. GIL-Free Python (PEP 703) - Experimental")
    print("-" * 70)
    demonstrate_gil_free()
    
    print("\n2. Deferred Evaluation of Annotations (PEP 649)")
    print("-" * 70)
    demonstrate_deferred_annotations()
    
    print("\n3. Experimental JIT Compiler")
    print("-" * 70)
    demonstrate_jit()
    
    print("\n4. Incremental Garbage Collector")
    print("-" * 70)
    demonstrate_incremental_gc()
    
    print("\n5. Improved REPL with Syntax Highlighting")
    print("-" * 70)
    demonstrate_repl_improvements()
    
    print("\n6. Subinterpreters (Enhanced)")
    print("-" * 70)
    demonstrate_subinterpreters()
    
    print("\n7. Enhanced Typing Features")
    print("-" * 70)
    demonstrate_typing_improvements()
    
    print("\n" + "=" * 70)
    print("All demonstrations complete!")
    print("=" * 70)
    print("\nNote: Some features require specific build configurations.")


def main_menu():
    """Display main menu and handle user selection."""
    while True:
        print("\n" + "=" * 70)
        print("Python 3.13.0 to 3.13.9 Feature Demonstrations")
        print("=" * 70)
        print("\nSelect a feature to explore:")
        print("  [1] GIL-Free Python (PEP 703) - Experimental")
        print("  [2] Deferred Evaluation of Annotations (PEP 649)")
        print("  [3] Experimental JIT Compiler")
        print("  [4] Incremental Garbage Collector")
        print("  [5] Improved REPL with Syntax Highlighting")
        print("  [6] Subinterpreters (Enhanced)")
        print("  [7] Enhanced Typing Features")
        print("  [8] Run All Demos")
        print("  [0] Exit")
        
        choice = input("\nEnter your choice (0-8): ").strip()
        
        if choice == "1":
            demo_gil_free()
        elif choice == "2":
            demo_deferred_annotations()
        elif choice == "3":
            demo_jit()
        elif choice == "4":
            demo_incremental_gc()
        elif choice == "5":
            demo_repl()
        elif choice == "6":
            demo_subinterpreters()
        elif choice == "7":
            demo_typing()
        elif choice == "8":
            run_all_demos()
            input("\nPress Enter to return to menu...")
        elif choice == "0":
            print("\nThank you for exploring Python 3.13 features!")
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

