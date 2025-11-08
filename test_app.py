#!/usr/bin/env python3
"""
Tests for the app module.
"""

import app

def test_greet():
    """Test the greet function."""
    assert app.greet("Alice") == "Hello, Alice!"
    assert app.greet("Bob") == "Hello, Bob!"

if __name__ == "__main__":
    test_greet()
    print("All tests passed!")
