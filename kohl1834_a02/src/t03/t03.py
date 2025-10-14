"""
-------------------------------------------------------
[This program asks the user for an integer that represent a date in the format YYYYMMDD and
then prints the date in the format YYYY/MM/DD.]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-09-29"
-------------------------------------------------------
"""

date = int(input("Enter a date in the format YYYYMMDD: "))

year = (date // 10000)

month = (date // 100) - (year * 100)

day = int(date % 100)

print(f"The reformatted date: {year:4d}/{month:0>2d}/{day:0>2d}")
