"""
-------------------------------------------------------
[Program to calculate and print compound interest ]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-09-21"
-------------------------------------------------------
"""
# Imports
principal = float(input("Enter principal amount: "))
interest = float(input("Enter interest %: "))
years = int(input('Enter number of years: '))
compounded = int(input("Enter the number of times compounded: "))
interest = interest*0.01
exponent = years*compounded
balance = (1+interest/compounded)**exponent
balance = balance*principal
print("Balance: ", balance)
