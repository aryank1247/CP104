"""
-------------------------------------------------------
[program to calculate total cost of dosas with user input information]
-------------------------------------------------------
Author:  Aryan Kohli
ID:      169091834
Email:   kohl1834@mylaurier.ca
__updated__ = "2024-09-21"
-------------------------------------------------------
"""
# Imports
cost = float(input("Enter the cost of one dosa: "))
number_of_dosas = int(input("Enter the number of dosas"))
price = cost*number_of_dosas
print("Total cost of", number_of_dosas, ": $", price)
