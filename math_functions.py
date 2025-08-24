"""
Mathematical functions for the MCP server.
These can be imported without starting the server.
"""

import math

def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b

def subtract(a: float, b: float) -> float:
    """Subtract b from a."""
    return a - b

def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b

def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def power(a: float, b: float) -> float:
    """Raise a to the power of b."""
    return a ** b

def square_root(a: float) -> float:
    """Calculate the square root of a."""
    if a < 0:
        raise ValueError("Cannot calculate square root of negative number")
    return math.sqrt(a)

def log(a: float, base: float = math.e) -> float:
    """Calculate logarithm of a with given base."""
    if a <= 0:
        raise ValueError("Cannot calculate logarithm of non-positive number")
    if base <= 0 or base == 1:
        raise ValueError("Invalid logarithm base")
    return math.log(a, base)

def modulus(a: float, b: float) -> float:
    """Calculate a modulo b."""
    if b == 0:
        raise ValueError("Cannot calculate modulo with zero")
    return a % b

def factorial(n: int) -> int:
    """Calculate factorial of n."""
    if n < 0:
        raise ValueError("Cannot calculate factorial of negative number")
    if not isinstance(n, int):
        raise ValueError("Factorial input must be an integer")
    return math.factorial(n)

def absolute_value(a: float) -> float:
    """Calculate absolute value of a."""
    return abs(a)

def sin(a: float) -> float:
    """Calculate sine of a (in radians)."""
    return math.sin(a)

def cos(a: float) -> float:
    """Calculate cosine of a (in radians)."""
    return math.cos(a)

def tan(a: float) -> float:
    """Calculate tangent of a (in radians)."""
    return math.tan(a)

def degrees_to_radians(degrees: float) -> float:
    """Convert degrees to radians."""
    return math.radians(degrees)

def radians_to_degrees(radians: float) -> float:
    """Convert radians to degrees."""
    return math.degrees(radians)
