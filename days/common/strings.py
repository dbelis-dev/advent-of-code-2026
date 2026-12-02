from __future__ import annotations


def wrap_slice(s: str, start: int, end: int) -> str:
    """
    Slice a string with wrapping.
    If 'end' index is before 'start', wrap around to the beginning.
    
    Parameters:
        s (str): The input string.
        start (int): Starting index (0-based).
        end (int): Ending index (exclusive).
    
    Returns:
        str: The wrapped slice.
    """
    length = len(s)
    # Normalize indices to be within range
    start %= length
    end %= length

    if start < end:
        # Normal slice
        return s[start:end]
    else:
        # Wrap slice: from start to end of string, then from beginning to end
        return s[start:] + s[:end]