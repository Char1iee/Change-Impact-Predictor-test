"""
Mathematical utility functions
"""

def foo(a: int, b: float) -> float:
    """
    Add an integer and a float.
    
    Args:
        a: An integer value
        b: A float value
    
    Returns:
        The sum of a and b as a float
    """
    return float(a) + b


def bar(x: str, y: int) -> str:
    """
    Concatenate a string with an integer.
    
    Args:
        x: A string value
        y: An integer value
    
    Returns:
        The concatenated string
    """
    return x + str(y)


def baz(x: float, y: float) -> float:
    """
    Multiply two float values.
    
    Args:
        x: First float value
        y: Second float value
    
    Returns:
        The product of x and y
    """
    return x * y

