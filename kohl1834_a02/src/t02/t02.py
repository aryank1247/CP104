"""
-------------------------------------------------------
[This program asks the user to enter a positive two-digit integer.
 The program then prints the difference of the two digits. ]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-09-29"
-------------------------------------------------------
"""
# Imports
number = int(input("Enter a positive digit number: "))

digit1 = int(number / 10)

digit2 = int(number % 10)

answer = digit1 - digit2

print(f"The difference of the digits of {number} is {answer}")
