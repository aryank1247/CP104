"""
-------------------------------------------------------
[assignment 9 task 5]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-11-19"
-------------------------------------------------------
"""
from functions import student_stats

with open("students.txt", "r") as wordFile:
    l_id, h_id, avg = student_stats(wordFile)

print(f"Lowest ID: {l_id}\nHighest ID: {h_id}\nAverage Mark: {avg}")
