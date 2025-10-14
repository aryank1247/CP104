"""
-------------------------------------------------------
[Calculates distance an object has fallen due to gravity given
    the time it is fallen.]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-10-01"
-------------------------------------------------------
"""
# Imports

"""
-------------------------------------------------------
Test module for the falling_distance function from functions.py
-------------------------------------------------------
"""

from functions import falling_distance


def main():
    """
    -------------------------------------------------------
    Tests the falling_distance function with various inputs.
    -------------------------------------------------------
    """
    # Test case 1: Sample execution
    result = falling_distance(15)
    print(f"falling_distance(15) = {result}")  # Expected output: ~1102.5

    # Additional test cases
    print(f"falling_distance(0) = {falling_distance(0)}")  # Expected output: 0.0
    print(f"falling_distance(10) = {falling_distance(10)}")  # Expected output: ~490.0
    print(f"falling_distance(20) = {falling_distance(20)}")  # Expected output: ~1960.0


if __name__ == "__main__":
    main()
