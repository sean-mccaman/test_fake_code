#!/usr/bin/env python3
"""
Input validation module.
"""

def validate_email(email):
    """Validate an email address."""
    if not email or "@" not in email:
        return False
    return True

def validate_phone(phone):
    """Validate a phone number."""
    # Simple validation - just check if it contains digits
    return any(char.isdigit() for char in phone)

def validate_username(username):
    """Validate a username."""
    if not username or len(username) < 3:
        return False
    return username.isalnum()
