from fastmcp import FastMCP
import math
import sys
from datetime import datetime
from typing import Any, TypedDict


class CalculationResult(TypedDict):
    success: bool
    result: float


class DateTimeResult(TypedDict):
    success: bool
    result: str

mcp = FastMCP("UtilityTools")


@mcp.tool
def add(a: float, b: float) -> CalculationResult:
    """
    Adds two numbers together.

    args:
     a: first number.
     b: second number.
    """
    try:
        result = a + b
        return {
            'success': True,
            'result': result
        }
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }


@mcp.tool
def subtract(a: float, b: float) -> CalculationResult:
    """
    subtracts second number(b) from first number(a).

    args:
     a: first number.
     b: second number.
    """

    try:
        result = a - b
        return {
                'success': True,
                'result': result
            }
    except Exception as e:
        return {
                'success': False,
                'error': str(e)
            }


@mcp.tool
def multiply(a: float, b: float) -> CalculationResult:
    """
    Multiplies two numbers.

    args:
     a: first number.
     b: second number.
    """

    try:
        result = a * b
        return {
                'success': True,
                'result': result
            }
    except Exception as e:
        return {
                'success': False,
                'error': str(e)
            }


@mcp.tool
def divide(a: float, b: float) -> CalculationResult:
    """
    Divides the first number (a) by the second number (b).
    Raises an error if trying to divide by zero.
    """
    try:
        result = a / b
        return {
                'success': True,
                'result': result
            }
    except Exception as e:
        return {
                'success': False,
                'error': str(e)
            }


@mcp.tool
def modulus(a: float, b: float) -> CalculationResult:
    """
    Modulus of two number.

    args:
     a: first number.
     b: second number.
    """

    try:
        result = a % b
        return {
                'success': True,
                'result': result
            }
    except Exception as e:
        return {
                'success': False,
                'error': str(e)
            }


@mcp.tool
def floor_division(a: float, b: float) -> CalculationResult:
    """
    Integer division of two number.

    args:
     a: first number.
     b: second number.
    """
    try:
        result = a // b
        return {
                'success': True,
                'result': result
                }
    except Exception as e:
        return {
                'success': False,
                'error': str(e)
                }


@mcp.tool
def power(base: float, exponent: float) -> CalculationResult:
    """
    Raises a base number to the power of an exponent (base^exponent).

    args:
     base: the number to be multiplied by itself.
     exponent: the number of items to multiply the base.
    """

    try:
        result = math.pow(base, exponent)
        return {
                    'success': True,
                    'result': result
                }
    except Exception as e:
        return {
                    'success': False,
                    'error': str(e)
                }


@mcp.tool
def square_root(x: float) -> CalculationResult:
    """
    Calculates the square root of a number.
    Raises an error for negative numbers.
    """
    try:
        result = math.sqrt(x)
        return {
                    'success': True,
                    'result': result
                }
    except Exception as e:
        return {
                    'success': False,
                    'error': str(e)
                }


@mcp.tool
def percentage(value: float, total: float) -> CalculationResult:
    """
    Calculates what percentage a value is of a total 
    """
    try:
        result = (value / total) * 100
        return {
                    'success': True,
                    'result': result
                }
    except Exception as e:
        return {
                    'success': False,
                    'error': str(e)
                }



@mcp.tool
def get_current_datetime() -> DateTimeResult:
    """
    Return the current local date and time.
    """
    try:
        result = datetime.now().astimezone().isoformat()
        return {
            'success': True,
            "result": result
        }
    except Exception as e:
        return {
            'success': False,
            "result": str(e)
        }


@mcp.tool
def word_count(text: str) -> CalculationResult:
    """Count words in text."""
    try:
        if not text.strip():
            return {
                'success': False,
                'error': "Text cannot be empty."
            }
        words = text.split()
        return {
            'success': True,
            "word_count": len(words)
        }
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }


if __name__ == "__main__":
    mcp.run(dev=False)