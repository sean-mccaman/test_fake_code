#!/usr/bin/env python3
"""
A simple application for testing purposes.
"""

def greet(name):
    """Return a greeting message."""
    return f"Hello, {name}!"

def farewell(name):
    """Return a farewell message."""
    return f"Goodbye, {name}!"

def main():
    """Main function."""
    print(greet("World"))
    print(farewell("World"))

if __name__ == "__main__":
    main()
