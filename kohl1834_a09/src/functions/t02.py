"""
-------------------------------------------------------
[assignment 9 task 2]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-11-19"
-------------------------------------------------------
"""
from functions import read_integers

with open("numbers.txt", "r") as wordFile:
    result = read_integers(wordFile)
print(result)
