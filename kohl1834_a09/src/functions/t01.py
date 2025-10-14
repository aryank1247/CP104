"""
-------------------------------------------------------
[assignment 9 task 1]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-11-19"
-------------------------------------------------------
"""

from functions import file_top

with open("students.txt", "r") as wordFile:
    file_top(wordFile, 5)  # Adjust the second argument (5) based on the number of lines you want to print

