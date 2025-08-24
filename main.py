from fastmcp import FastMCP
import math

mcp = FastMCP("MathsTools")

@mcp.tool
def add(a: float, b: float) -> float:
    """Adds two numbers together."""
    return a + b

@mcp.tool
def subtract(a: float, b: float) -> float:
    """Subtract two numbers together."""
    return a - b

@mcp.tool
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b

@mcp.tool
def divide(a: float, b: float) -> float:
    """Divide two numbers. Raises an error if dividing by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

@mcp.tool
def power(a: float, b: float) -> float:
    """Raise a number to the power of another number (a^b)."""
    return a ** b

@mcp.tool
def log(a: float, base: float = 10.0) -> float:
    """Calculate the logarithm of a number with the specified base (default base 10).
    
    Args:
        a: The number to calculate logarithm for (must be positive)
        base: The base of the logarithm (must be positive and not equal to 1, default is 10)
    """
    if a <= 0:
        raise ValueError("Logarithm input must be positive")
    if base <= 0 or base == 1:
        raise ValueError("Logarithm base must be positive and not equal to 1")
    
    return math.log(a) / math.log(base)

@mcp.tool
def modulus(a: float, b: float) -> float:
    """Calculate the modulus (remainder) of a divided by b."""
    if b == 0:
        raise ValueError("Cannot calculate modulus with zero divisor")
    return a % b

@mcp.tool
def square_root(a: float) -> float:
    """Calculate the square root of a number."""
    if a < 0:
        raise ValueError("Cannot calculate square root of negative number")
    return math.sqrt(a)

@mcp.tool
def factorial(n: int) -> int:
    """Calculate the factorial of a non-negative integer."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if not isinstance(n, int):
        raise ValueError("Factorial requires an integer input")
    return math.factorial(n)

@mcp.tool
def absolute_value(a: float) -> float:
    """Calculate the absolute value of a number."""
    return abs(a)

@mcp.tool
def sin(a: float) -> float:
    """Calculate the sine of a number (in radians)."""
    return math.sin(a)

@mcp.tool
def cos(a: float) -> float:
    """Calculate the cosine of a number (in radians)."""
    return math.cos(a)

@mcp.tool
def tan(a: float) -> float:
    """Calculate the tangent of a number (in radians)."""
    return math.tan(a)

@mcp.tool
def degrees_to_radians(degrees: float) -> float:
    """Convert degrees to radians."""
    return math.radians(degrees)

@mcp.tool
def radians_to_degrees(radians: float) -> float:
    """Convert radians to degrees."""
    return math.degrees(radians)

mcp.run()