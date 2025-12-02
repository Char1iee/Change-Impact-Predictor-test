"""
String utility functions
"""

def process_text(text: str, count: int) -> str:
    """
    Process text by repeating it a certain number of times.
    
    Args:
        text: The text to process
        count: Number of times to repeat
    
    Returns:
        The repeated text
    """
    return text * count


def combine_strings(s1: str, s2: str) -> str:
    """
    Combine two strings with a separator.
    
    Args:
        s1: First string
        s2: Second string
    
    Returns:
        Combined string with separator
    """
    return s1 + "-" + s2

