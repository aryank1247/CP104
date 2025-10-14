"""
-------------------------------------------------------
[assignment 9 task 3]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-11-19"
-------------------------------------------------------
"""
from functions import file_statistics

with open("addresses.txt", "r") as wordFile:
    ucount, lcount, dcount, wcount, rcount = file_statistics(wordFile)
    result_string = f"{ucount}, {lcount}, {dcount}, {wcount}, {rcount}"
    print(result_string)
