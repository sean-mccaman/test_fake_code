#!/usr/bin/env python3
"""
A simple logging module.
"""

import datetime

def log(message):
    """Log a message with timestamp."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {message}")

def log_error(message):
    """Log an error message."""
    log(f"ERROR: {message}")

def log_info(message):
    """Log an info message."""
    log(f"INFO: {message}")
